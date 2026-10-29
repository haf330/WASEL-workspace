"""Create a private local test reference; never modify or publish the source data."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from zipfile import ZipFile

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
VERSION = "wasel-routing-test-v1"
COLUMNS = {
    "A": "Warehouse code",
    "B": "Warehouse",
    "C": "Route code",
    "D": "Route name",
    "F": "Old city",
    "G": "Area",
    "J": "Share of area",
    "P": "Check",
}


def read_rows(path: Path) -> list[dict]:
    with ZipFile(path) as archive:
        strings = [
            "".join(node.itertext())
            for node in ET.fromstring(archive.read("xl/sharedStrings.xml")).findall(
                "m:si", NS
            )
        ]
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        sheets = workbook.findall("m:sheets/m:sheet", NS)
        sheet = next(
            sheet for sheet in sheets if sheet.attrib["name"] == "Area to route"
        )
        rel_id = sheet.attrib[
            "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
        ]
        relations = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        target = next(
            rel.attrib["Target"] for rel in relations if rel.attrib["Id"] == rel_id
        )
        member = target.lstrip("/") if target.startswith("/") else f"xl/{target}"
        root = ET.fromstring(archive.read(member))
        rows = []
        for row in root.findall("m:sheetData/m:row", NS):
            result = {"source_row": int(row.attrib["r"])}
            for cell in row.findall("m:c", NS):
                column = re.sub(r"\d", "", cell.attrib["r"])
                if column not in COLUMNS:
                    continue
                if cell.find("m:f", NS) is not None:
                    raise ValueError("Routing inputs must be literal values")
                value = cell.find("m:v", NS)
                if cell.attrib.get("t") == "inlineStr":
                    text = "".join(cell.find("m:is", NS).itertext())
                elif value is None:
                    text = ""
                else:
                    text = (
                        strings[int(value.text)]
                        if cell.attrib.get("t") == "s"
                        else value.text
                    )
                result[column] = text
            if result["source_row"] == 1:
                if any(
                    result.get(column) != label for column, label in COLUMNS.items()
                ):
                    raise ValueError("Unexpected source column labels")
            elif "G" in result:
                rows.append(result)
        return rows


def route_key(route: str) -> tuple[str, int]:
    match = re.fullmatch(r"([A-Za-z]+)(\d+)", route)
    if match is None:
        raise ValueError(f"Route code has no supported numeric suffix: {route!r}")
    return match[1], int(match[2])


def curate(rows: list[dict], source_hash: str) -> tuple[dict, dict]:
    warned = {(row["F"], row["G"]) for row in rows if row.get("P", "").strip()}
    kept_groups = defaultdict(list)
    excluded = []
    for row in rows:
        if (row["F"], row["G"]) in warned:
            excluded.append(
                {
                    "source_row": row["source_row"],
                    "area": row["G"],
                    "area_context": row["F"],
                    "warning": row.get("P", ""),
                }
            )
            continue
        service = "bulky" if row["J"] == "Bulky and heavy only" else "normal"
        if service == "normal" and row["J"] not in {"1", "0.5", "0.67", "0.33"}:
            raise ValueError("Unexpected source service/share value")
        kept_groups[(row["F"], row["G"], service)].append(row)
    selected = []
    overrides = []
    for (context, area, service), candidates in kept_groups.items():
        if len({row["A"] for row in candidates}) != 1:
            raise ValueError(
                "Same-service cross-warehouse conflict needs an explicit decision"
            )
        prefixes = {route_key(row["C"])[0] for row in candidates}
        if len(prefixes) != 1:
            raise ValueError(
                "Different route families cannot be ranked by numeric suffix"
            )
        candidates.sort(key=lambda row: (route_key(row["C"])[1], row["source_row"]))
        if len({row["C"] for row in candidates}) != len(candidates):
            raise ValueError("Duplicate same-service route rows need review")
        chosen = candidates[0]
        if len(candidates) > 1:
            if service != "normal":
                raise ValueError("Unexpected multiple bulky routes")
            overrides.append(
                {
                    "area": area,
                    "area_context": context,
                    "chosen_route": chosen["C"],
                    "discarded_routes": [row["C"] for row in candidates[1:]],
                    "source_rows": [row["source_row"] for row in candidates],
                }
            )
        selected.append(
            {
                "reference": f"{VERSION}:source-row-{chosen['source_row']}",
                "area": area,
                "area_context": context,
                "service": service,
                "branch_id": chosen["A"],
                "branch_name": chosen["B"],
                "route_id": chosen["C"],
                "route_name": chosen["D"],
                "source_row": chosen["source_row"],
            }
        )
    selected.sort(
        key=lambda row: (
            row["branch_id"],
            *route_key(row["route_id"]),
            row["area"].casefold(),
            row["service"],
        )
    )
    areas = {(row["area_context"], row["area"]) for row in selected}
    counts = {
        "source_rows": len(rows),
        "source_areas": len({(r["F"], r["G"]) for r in rows}),
        "excluded_warning_areas": len(warned),
        "excluded_warning_rows": len(excluded),
        "retained_areas": len(areas),
        "retained_assignments": len(selected),
        "normal_assignments": sum(row["service"] == "normal" for row in selected),
        "bulky_assignments": sum(row["service"] == "bulky" for row in selected),
        "resolved_conflicts": len(overrides),
        "discarded_conflict_rows": sum(
            len(item["discarded_routes"]) for item in overrides
        ),
        "routes": len({row["route_id"] for row in selected}),
        "warehouses": len({row["branch_id"] for row in selected}),
    }
    assert counts["source_rows"] == (
        counts["excluded_warning_rows"]
        + counts["discarded_conflict_rows"]
        + len(selected)
    )
    assert all(
        sum(
            r["service"] == "normal" and (r["area_context"], r["area"]) == area
            for r in selected
        )
        == 1
        for area in areas
    )
    data = {
        "version": VERSION,
        "status": "owner_curated_test_reference",
        "source_sha256": source_hash,
        "source_sheet": "Area to route",
        "coverage_complete": False,
        "policy": {
            "warning_filter": "Remove all assignments for any area/context with a nonblank Check cell",
            "ordinary_conflict": "Lowest numeric route suffix within the same family and warehouse",
            "service_separation": "Keep normal and bulky assignments distinct",
            "area_context": "Original legacy grouping; not a verified geographic boundary",
            "no_match": "Unresolved; no outside-coverage inference",
            "authority": "Test overrides, not confirmed active Talabetak routing",
            "weight_basis": "total_order_kg_assumed_for_testing",
            "bulky_above_kg": "10",
            "weight_required_all_orders": True,
            "weight_policy_implemented_in_intake": False,
        },
        "counts": counts,
        "assignments": selected,
    }
    audit = {
        "version": VERSION,
        "source_sha256": source_hash,
        "counts": counts,
        "excluded": excluded,
        "route_overrides": overrides,
    }
    return data, audit


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    digest = hashlib.sha256(args.source.read_bytes()).hexdigest()
    data, audit = curate(read_rows(args.source), digest)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for name, content in ((f"{VERSION}.json", data), (f"{VERSION}-audit.json", audit)):
        destination = args.output_dir / name
        serialized = json.dumps(content, ensure_ascii=False, indent=2) + "\n"
        if (
            destination.exists()
            and destination.read_text(encoding="utf-8") != serialized
        ):
            raise ValueError(
                "Refusing to overwrite changed working data; choose another directory"
            )
        destination.write_text(serialized, encoding="utf-8")
    assert hashlib.sha256(args.source.read_bytes()).hexdigest() == digest
    print(json.dumps(data["counts"]))


if __name__ == "__main__":
    main()
