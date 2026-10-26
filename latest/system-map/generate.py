"""Build a source-backed learning map. Run from any directory with Python 3.12+."""

import ast
import hashlib
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
APP = ROOT / "WASEL"
SRC = APP / "src"


def git(*args):
    return subprocess.check_output(["git", "-C", str(APP), *args], text=True).strip()


DESCRIPTIONS = {
    "CanonicalOrderDraft": "Complete order details before confirmation. Local validation only; no company order is created.",
    "GeoResolution": "One supplied geographic conclusion beside an order. Checks shape and address matching; performs no geographic reasoning.",
    "OrderConfirmation": "Records who approved which business details, when, and the evidence reference. Does not authenticate that actor.",
    "OrderSubmission": "Frozen core inputs and the reported state of one WASEL creation request. Distinct from the logical order.",
    "OrderCaseFile": "Current complete order, current geography, optional confirmation/submission, and official company number. No persistence.",
    "AccountContextRequest": "Trusted channel actor reference and optional selected merchant. Website/warehouse require merchant selection.",
    "AccountOrderDefaults": "Optional currency, phone region and delivery country, each paired with its merchant/company source.",
    "MerchantChoice": "One company-supplied authorized merchant option. Unique IDs matter; names may repeat.",
    "AccountContext": "Operation-start actor, merchant, entry mode, defaults and check time. Company actions must enforce current authority.",
    "AccountContextResult": "Ready context, at least two merchant choices, or a distinct failure with a safe reason.",
    "CompanyOrderValidationRequest": "Complete order plus matching actor/merchant/entry context and optional matching geography.",
    "CompanyValidationIssue": "Mapped company error or warning with canonical affected fields. No replacement values.",
    "UnavailableCompanyCheck": "A named company check that could not run; required is an explicit strict boolean.",
    "CompanyOrderValidationResult": "Separate report of completed checks, partial coverage or failure. A completed report may still contain blocking errors.",
    "CompanyOrderCreationRequest": "Exact confirmed creation inputs and a supplied submission UUID. Prior validation report is deliberately absent.",
    "CompanyOrderCreationResult": "Reported accepted/rejected/failed/unknown outcome, submission snapshot, fingerprint, and acceptance number or rejection details.",
    "CompanyOrderLookupRequest": "Original exact creation request plus lookup-operation account context. Only merchant agreement is required here.",
    "CompanyOrderLookupResult": "Evidence report for one saved creation request. Found needs an official number; every other outcome needs a reason.",
    "AccountContextPort": "Interface only: resolve operation-start company context. No adapter or authentication runs.",
    "CompanyOrderValidationPort": "Interface only: validate without creating or reserving an order. No actual company checks run.",
    "CompanyOrderCreationPort": "Interface only: ask the company to create one confirmed order. No adapter, retry or lookup runs.",
    "CompanyOrderLookupPort": "Interface only: read the outcome of one saved creation request. No search, polling or create runs.",
    "_Record": "Module-local base record: frozen, unknown fields forbidden, defaults validated. Repeated names are separate classes.",
}

METHOD_NOTES = {
    "trim_identity_text": "Strip outer whitespace from merchant ID, creator ID and customer name before field validation.",
    "reject_numeric_name": "Reject customer names made only of digits and whitespace.",
    "reject_blank_text": "Reject whitespace-only optional text while preserving nonblank stored text.",
    "reject_blank_references": "Reject whitespace-only entries in the reference tuple.",
    "normalize_phone": "Validate phone punctuation and numbering metadata, normalize 00 to +, require context for national numbers, store E.164. Does not prove reachability.",
    "require_exact_amount": "Reject float and bool before Decimal conversion. Bounds and finite-value rules come from field annotations.",
    "resolve_currency": "Use explicit currency if present, otherwise the caller's default_currency validation context.",
    "normalize_timestamp": "Convert the timezone-aware datetime to UTC. AwareDatetime rejects a missing timezone.",
    "check_consistency": "Require currency for nonzero price and updated_at at or after created_at.",
    "require_website_selection": "Require merchant_id for portal and warehouse requests. WhatsApp may omit it.",
    "require_supported_phone_region": "Require supplied phone region to exist in phonenumbers metadata.",
    "require_default_sources": "Require each supplied default and its provenance to appear together.",
    "check_result": "Enforce exclusive ready/selection/failure shapes and unique IDs for at least two choices.",
    "check_inputs": "Validate the actor/merchant/entry relationships and optional geography; creation also requires matching confirmer and approved content.",
    "require_known_fields": "Accept only canonical order fields, country_context, or geo_resolution.<field> as affected-field names.",
    "check_merchant": "Require lookup account merchant to equal the original creation order's merchant. Does not require the original actor or grant access.",
    "check_submission": "Enforce empty not_attempted shape; attempted reference/order/time; outcome reasons; submitted geography matching.",
    "check_case": "Check current geography/confirmation, attempted submission approval, event ordering and accepted official-number consistency.",
    "draft_id": "Return the nested order UUID. No second case identifier is stored.",
    "submission_status": "Return nested submission status, or not_attempted by WASEL when submission is absent.",
    "_not_blank": "Reusable annotation callback: reject whitespace-only text.",
    "_utc": "Reusable annotation callback: normalize a timezone-aware datetime to UTC.",
    "needs_operations_review": "Return true for unresolved/failed geography; the case also returns true when current geography is absent. This flag sends no notification.",
}


def segment(text, node):
    return ast.get_source_segment(text, node) or ast.unparse(node)


def signature(node):
    prefix = "async def" if isinstance(node, ast.AsyncFunctionDef) else "def"
    result = f"{prefix} {node.name}({ast.unparse(node.args)})"
    if node.returns:
        result += " -> " + ast.unparse(node.returns)
    return result


files, classes, functions, values = [], [], [], []
trees = {}
for path in sorted((SRC / "wasel_core").rglob("*.py")):
    text = path.read_text()
    tree = ast.parse(text)
    module = ".".join(path.relative_to(SRC).with_suffix("").parts)
    file = str(path.relative_to(APP))
    imports = {}
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module:
            for item in node.names:
                imports[item.asname or item.name] = f"{node.module}.{item.name}"
    files.append(
        {
            "id": module,
            "file": file,
            "doc": ast.get_docstring(tree) or "",
            "sha256": hashlib.sha256(text.encode()).hexdigest(),
            "lines": len(text.splitlines()),
            "imports": imports,
        }
    )
    trees[module] = (tree, text, imports)
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            class_id = f"{module}.{node.name}"
            bases = [ast.unparse(b) for b in node.bases]
            kind = (
                "enum"
                if "StrEnum" in bases
                else "port"
                if "Protocol" in bases
                else "base"
                if node.name.startswith("_")
                else "record"
            )
            fields, members, config = [], [], []
            for child in node.body:
                if isinstance(child, ast.AnnAssign) and isinstance(
                    child.target, ast.Name
                ):
                    fields.append(
                        {
                            "name": child.target.id,
                            "type": ast.unparse(child.annotation),
                            "default": segment(text, child.value)
                            if child.value
                            else None,
                            "line": child.lineno,
                            "required": child.value is None,
                        }
                    )
                elif isinstance(child, ast.Assign):
                    for target in child.targets:
                        if isinstance(target, ast.Name):
                            (members if kind == "enum" else config).append(
                                {
                                    "name": target.id,
                                    "value": segment(text, child.value),
                                    "line": child.lineno,
                                }
                            )
            classes.append(
                {
                    "id": class_id,
                    "name": node.name,
                    "module": module,
                    "file": file,
                    "line": node.lineno,
                    "end": node.end_lineno,
                    "kind": kind,
                    "bases": bases,
                    "doc": ast.get_docstring(node) or "",
                    "summary": DESCRIPTIONS.get(
                        node.name, "Allowed named values shared by domain contracts."
                    ),
                    "fields": fields,
                    "members": members,
                    "config": config,
                    "source": segment(text, node),
                }
            )
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                if isinstance(target, ast.Name):
                    values.append(
                        {
                            "id": f"{module}.{target.id}",
                            "name": target.id,
                            "module": module,
                            "file": file,
                            "line": node.lineno,
                            "type": ast.unparse(node.annotation)
                            if isinstance(node, ast.AnnAssign)
                            else "inferred",
                            "value": segment(text, node.value),
                        }
                    )

    # Enumerate all definitions, including private helpers and inline default factories.
    def visit(node, owner=None, module=module, file=file, text=text):
        for child in ast.iter_child_nodes(node):
            if isinstance(child, ast.ClassDef):
                visit(child, f"{module}.{child.name}")
            elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
                name = (
                    child.name
                    if not isinstance(child, ast.Lambda)
                    else f"<lambda@{child.lineno}>"
                )
                decorators = [
                    ast.unparse(d) for d in getattr(child, "decorator_list", [])
                ]
                function_id = f"{owner or module}.{name}"
                doc = (
                    ast.get_docstring(child)
                    if not isinstance(child, ast.Lambda)
                    else None
                )
                functions.append(
                    {
                        "id": function_id,
                        "name": name,
                        "owner": owner,
                        "module": module,
                        "file": file,
                        "line": child.lineno,
                        "end": child.end_lineno,
                        "signature": signature(child)
                        if not isinstance(child, ast.Lambda)
                        else segment(text, child),
                        "decorators": decorators,
                        "kind": "factory"
                        if isinstance(child, ast.Lambda)
                        else "port declaration"
                        if ".ports." in module
                        else "property"
                        if "property" in decorators
                        else "validator"
                        if any("validator(" in d for d in decorators)
                        else "helper",
                        "doc": doc or "",
                        "summary": METHOD_NOTES.get(
                            name,
                            (doc.split("\n\n")[0].replace("\n", " ") if doc else None)
                            or (
                                "Generate a local UTC default timestamp."
                                if isinstance(child, ast.Lambda)
                                else "See exact implementation and validation errors below."
                            ),
                        ),
                        "source": segment(text, child),
                        "calls": sorted(
                            {
                                ast.unparse(n.func)
                                for n in ast.walk(child)
                                if isinstance(n, ast.Call)
                            }
                        ),
                        "errors": sorted(
                            {
                                segment(text, n.exc.args[0])
                                for n in ast.walk(child)
                                if isinstance(n, ast.Raise)
                                and isinstance(n.exc, ast.Call)
                                and n.exc.args
                            }
                        ),
                    }
                )
                visit(child, function_id)
            else:
                visit(child, owner)

    visit(tree)

class_index = {c["id"]: c for c in classes}
function_index = {f["id"]: f for f in functions}
value_index = {v["id"]: v for v in values}


def resolve(module, name):
    local = f"{module}.{name}"
    if local in class_index or local in function_index or local in value_index:
        return local
    candidate = trees[module][2].get(name)
    # Follow package re-exports, including test imports through domain/__init__.py.
    seen = set()
    while candidate and candidate not in seen:
        seen.add(candidate)
        parent, _, symbol = candidate.rpartition(".")
        exported = trees.get(parent + ".__init__")
        if not exported or symbol not in exported[2]:
            break
        candidate = exported[2][symbol]
    return candidate


def named_type(module, expression):
    for node in ast.walk(ast.parse(expression, mode="eval")):
        if isinstance(node, ast.Name):
            candidate = resolve(module, node.id)
            if candidate in class_index:
                return candidate
    return None


def typed_reference(module, expression, bindings):
    if isinstance(expression, ast.Name):
        return bindings.get(expression.id) or resolve(module, expression.id)
    if isinstance(expression, ast.Attribute):
        owner = typed_reference(module, expression.value, bindings)
        if owner in class_index:
            cls = class_index[owner]
            field = next(
                (f for f in cls["fields"] if f["name"] == expression.attr), None
            )
            if field:
                return named_type(cls["module"], field["type"])
            candidate = owner + "." + expression.attr
            if candidate in function_index:
                return candidate
    return None


edges = []
for c in classes:
    for field in c["fields"]:
        for name in sorted(
            {
                n.id
                for n in ast.walk(ast.parse(field["type"], mode="eval"))
                if isinstance(n, ast.Name)
            }
        ):
            dest = resolve(c["module"], name)
            if dest in class_index or dest in value_index:
                edges.append(
                    {
                        "from": c["id"],
                        "to": dest,
                        "label": field["name"],
                        "kind": "field type",
                    }
                )
    for base in c["bases"]:
        dest = resolve(c["module"], base)
        if dest in class_index:
            edges.append(
                {"from": c["id"], "to": dest, "label": "inherits", "kind": "inherits"}
            )
for f in functions:
    node = next(
        n
        for n in ast.walk(trees[f["module"]][0])
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda))
        and n.lineno == f["line"]
    )
    bindings = {"self": f["owner"], "cls": f["owner"]}
    for arg in node.args.args + node.args.kwonlyargs:
        if arg.annotation:
            candidate = named_type(f["module"], ast.unparse(arg.annotation))
            if candidate:
                bindings[arg.arg] = candidate
    for assignment in ast.walk(node):
        if isinstance(assignment, ast.Assign):
            candidate = typed_reference(f["module"], assignment.value, bindings)
            if candidate:
                for target in assignment.targets:
                    if isinstance(target, ast.Name):
                        bindings[target.id] = candidate
    f["typed_inputs"] = {
        key: value for key, value in bindings.items() if key not in ("self", "cls")
    }
    if f["name"] == "check_outcome" and f["owner"]:
        owner_name = class_index[f["owner"]]["name"]
        f["summary"] = {
            "GeoResolution": "Require locality/branch/route and no reasons when resolved; otherwise require reasons. Failed needs a technical reason; technical-only failure cannot use unresolved.",
            "CompanyOrderValidationResult": "Enforce completed/incomplete/failure shapes. Incomplete needs unavailable checks; failures need a reason. Access denied cannot expose issues.",
            "CompanyOrderCreationResult": "Permit only accepted/rejected/failed/unknown. Exactly accepted needs a number. Only rejected has classification; invalid_input needs blocking error issues.",
            "CompanyOrderLookupResult": "Found requires an official number and no reason. Every non-found outcome requires a reason and forbids the number. Evidence truth remains external.",
        }.get(owner_name, f["summary"])
    for call in f["calls"]:
        parts = call.split(".")
        if parts[0] in ("self", "cls") and f["owner"]:
            dest = f["owner"] + "." + ".".join(parts[1:])
        else:
            dest = resolve(f["module"], parts[0])
            if dest and len(parts) > 1:
                dest += "." + ".".join(parts[1:])
        if dest in function_index:
            edges.append(
                {"from": f["id"], "to": dest, "label": call, "kind": "direct call"}
            )
    for call in (n for n in ast.walk(node) if isinstance(n, ast.Call)):
        dest = typed_reference(f["module"], call.func, bindings)
        edge = {
            "from": f["id"],
            "to": dest,
            "label": ast.unparse(call.func),
            "kind": "direct call",
        }
        if dest in function_index and edge not in edges:
            edges.append(edge)
    f["value_references"] = sorted(
        {
            resolve(f["module"], n.id)
            for n in ast.walk(node)
            if isinstance(n, ast.Name) and resolve(f["module"], n.id) in value_index
        }
    )
    if f["kind"] == "port declaration":
        node = next(
            n
            for n in ast.walk(trees[f["module"]][0])
            if isinstance(n, ast.AsyncFunctionDef) and n.name == f["name"]
        )
        for arg in node.args.args:
            if arg.annotation:
                dest = resolve(f["module"], ast.unparse(arg.annotation))
                if dest in class_index:
                    edges.append(
                        {
                            "from": f["owner"],
                            "to": dest,
                            "label": "accepts " + arg.arg,
                            "kind": "port input",
                        }
                    )
        if node.returns:
            dest = resolve(f["module"], ast.unparse(node.returns))
            if dest in class_index:
                edges.append(
                    {
                        "from": f["owner"],
                        "to": dest,
                        "label": "returns",
                        "kind": "port output",
                    }
                )

tests = []
for path in sorted((APP / "tests").rglob("*.py")):
    tree = ast.parse(path.read_text())
    references = set()
    for n in ast.walk(tree):
        if (
            isinstance(n, ast.ImportFrom)
            and n.module
            and n.module.startswith("wasel_core")
        ):
            for a in n.names:
                direct = f"{n.module}.{a.name}"
                exports = trees.get(n.module + ".__init__")
                references.add(exports[2].get(a.name, direct) if exports else direct)
    tests.append(
        {
            "file": str(path.relative_to(APP)),
            "functions": [
                n.name
                for n in ast.walk(tree)
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                and n.name.startswith("test_")
            ],
            "references": sorted(references),
        }
    )

data = {
    "commit": git("rev-parse", "HEAD"),
    "date": "2026-10-26",
    "files": files,
    "classes": classes,
    "functions": functions,
    "values": values,
    "edges": edges,
    "tests": tests,
}
(HERE / "inventory.json").write_text(
    json.dumps(data, indent=2, ensure_ascii=False) + "\n"
)
template = (HERE / "template.html").read_text()
payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
assert template.count("__SYSTEM_MAP_DATA__") == 1
(HERE / "wasel-system-map.html").write_text(
    template.replace("__SYSTEM_MAP_DATA__", payload)
)

overview = (HERE / "guide.md").read_text()
lines = [
    overview,
    "\n## Complete source inventory\n",
    f"Application commit: `{data['commit']}`. Generated from {len(files)} production Python files.\n",
    "This inventory includes every locally declared class, method, function, inline lambda factory, model field, enum member, and module-level assignment. It excludes third-party internals and test helpers from the production map. Test files and test names are listed separately. Type edges describe stored fields or signatures, not network calls. Direct-call edges are statically resolved references, not a trace of execution. Pydantic invokes validators and annotation callbacks during validated construction.\n",
]
for module in files:
    lines.extend(
        [
            f"\n### {module['id']}\n",
            f"Source: `WASEL/{module['file']}`. SHA-256: `{module['sha256']}`.\n",
            module["doc"] + "\n",
        ]
    )
    mc = [c for c in classes if c["module"] == module["id"]]
    if any(c["fields"] for c in mc):
        lines.append("```mermaid\nflowchart LR")
        ids = {c["id"] for c in mc}
        relevant = [e for e in edges if e["from"] in ids and e["to"] in class_index]
        node_ids = sorted(ids | {e["to"] for e in relevant})
        names = {v: f"n{i}" for i, v in enumerate(node_ids)}
        for v in node_ids:
            lines.append(f'  {names[v]}["{class_index[v]["name"]}"]')
        for e in relevant:
            lines.append(f'  {names[e["from"]]} -->|"{e["label"]}"| {names[e["to"]]}')
        lines.append("```\n")
    for c in mc:
        lines.extend(
            [
                f"\n#### {c['name']} — {c['kind']}\n",
                f"`WASEL/{c['file']}:{c['line']}`\n",
                c["summary"] + "\n",
            ]
        )
        if c["doc"]:
            lines.append(c["doc"] + "\n")
        if c["fields"]:
            lines.extend(["| Field | Type | Default |", "| --- | --- | --- |"])
            for field in c["fields"]:
                typ = field["type"].replace("|", "\\|")
                default = (
                    field["default"]
                    if field["default"] is not None
                    else "REQUIRED (even if nullable)"
                ).replace("|", "\\|")
                lines.append(f"| `{field['name']}` | `{typ}` | `{default}` |")
        if c["members"]:
            lines.extend([f"- `{m['name']} = {m['value']}`" for m in c["members"]])
        if c["config"]:
            lines.extend([f"- `{v['name']} = {v['value']}`" for v in c["config"]])
    for f in [f for f in functions if f["module"] == module["id"]]:
        lines.extend(
            [
                f"\n#### {f['id'].removeprefix(module['id'] + '.')} — {f['kind']}\n",
                f"`WASEL/{f['file']}:{f['line']}`\n",
                "```python\n"
                + "\n".join("@" + d for d in f["decorators"])
                + ("\n" if f["decorators"] else "")
                + f["signature"]
                + "\n```\n",
                f["summary"] + "\n",
            ]
        )
        if f["calls"]:
            lines.append(
                "Static call expressions: "
                + ", ".join(f"`{v}`" for v in f["calls"])
                + ".\n"
            )
        if f["errors"]:
            lines.append(
                "Explicit raised messages: "
                + "; ".join(f"`{v}`" for v in f["errors"])
                + ".\n"
            )
    for v in [v for v in values if v["module"] == module["id"]]:
        lines.extend(
            [
                f"\n#### Module value `{v['name']}`\n",
                f"`WASEL/{v['file']}:{v['line']}`\n",
                "```python\n" + v["name"] + " = " + v["value"] + "\n```\n",
            ]
        )
lines.append(
    "\n## Test evidence index\n\nTest names are evidence locations, not proof of live company or LLM behavior. Parametrization means function counts differ from collected test-case counts.\n"
)
for t in tests:
    lines.extend([f"\n### `{t['file']}`\n", *[f"- `{n}`" for n in t["functions"]]])
(HERE / "reference.md").write_text("\n".join(lines) + "\n")
print(
    json.dumps(
        {
            "files": len(files),
            "classes": len(classes),
            "records": sum(c["kind"] == "record" for c in classes),
            "ports": sum(c["kind"] == "port" for c in classes),
            "enums": sum(c["kind"] == "enum" for c in classes),
            "functions_including_lambdas": len(functions),
            "fields": sum(len(c["fields"]) for c in classes),
            "enum_members": sum(len(c["members"]) for c in classes),
            "module_values": len(values),
            "edges": len(edges),
        },
        indent=2,
    )
)
