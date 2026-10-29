"""Check every saved workbook cell against JSON and all choices against source rows."""

import argparse
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

from curate import NS, read_rows, route_key


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("data", type=Path)
    parser.add_argument("workbook", type=Path)
    args = parser.parse_args()
    data = json.loads(args.data.read_text(encoding="utf-8"))
    assert hashlib.sha256(args.source.read_bytes()).hexdigest() == data["source_sha256"]
    source = read_rows(args.source)
    by_row = {row["source_row"]: row for row in source}
    warned = {(row["F"], row["G"]) for row in source if row.get("P", "").strip()}
    selected_keys = set()
    for item in data["assignments"]:
        key = item["area_context"], item["area"], item["service"]
        assert key not in selected_keys
        selected_keys.add(key)
        assert key[:2] not in warned
        raw = by_row[item["source_row"]]
        assert (raw["A"], raw["B"], raw["C"], raw["D"], raw["F"], raw["G"]) == (
            item["branch_id"],
            item["branch_name"],
            item["route_id"],
            item["route_name"],
            item["area_context"],
            item["area"],
        )
        candidates = [
            row
            for row in source
            if (row["F"], row["G"]) == key[:2]
            and (row["J"] == "Bulky and heavy only") == (key[2] == "bulky")
        ]
        assert item["route_id"] == min((row["C"] for row in candidates), key=route_key)
    assert len(selected_keys) == data["counts"]["retained_assignments"]
    assert len({key[:2] for key in selected_keys}) == data["counts"]["retained_areas"]
    assert len(warned) == data["counts"]["excluded_warning_areas"]
    fields = [
        "area",
        "area_context",
        "service",
        "branch_id",
        "branch_name",
        "route_id",
        "route_name",
    ]
    with ZipFile(args.workbook) as archive:
        strings = [
            "".join(node.itertext())
            for node in ET.fromstring(archive.read("xl/sharedStrings.xml")).findall(
                "m:si", NS
            )
        ]
        root = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
        saved = []
        for row in root.findall("m:sheetData/m:row", NS):
            if int(row.attrib["r"]) < 8:
                continue
            values = []
            for cell in row.findall("m:c", NS):
                assert cell.find("m:f", NS) is None
                value = cell.find("m:v", NS)
                if cell.attrib.get("t") == "inlineStr":
                    values.append("".join(cell.find("m:is", NS).itertext()))
                else:
                    values.append(
                        strings[int(value.text)]
                        if cell.attrib.get("t") == "s"
                        else value.text
                    )
            saved.append(values)
        assert saved == [
            [item[field] for field in fields] for item in data["assignments"]
        ]
        pane = root.find("m:sheetViews/m:sheetView/m:pane", NS)
        assert pane is not None and pane.attrib.get("ySplit") == "7"
        table = ET.fromstring(archive.read("xl/tables/table1.xml"))
        assert table.attrib["ref"] == f"A7:G{len(saved) + 7}"
        assert table.find("m:autoFilter", NS) is not None
    print(
        json.dumps(
            {
                "verified_assignments": len(saved),
                "verified_areas": len({k[:2] for k in selected_keys}),
                "excluded_warning_areas": len(warned),
                "source_hash_unchanged": True,
                "all_exported_cells_match_json": True,
                "frozen_pane": pane.attrib,
            }
        )
    )


if __name__ == "__main__":
    main()
