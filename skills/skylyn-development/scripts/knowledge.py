"""Offline SkyLyn navigation. Search results are pointers, never proof of compliance."""
import argparse
import json
import re
import sys
import hashlib
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
REF = SKILL / "references"

def load(name):
    return json.loads((REF / name).read_text(encoding="utf-8"))

def normalized(s):
    return re.sub(r"[\W_]+", "", s.casefold())

def find_repo(explicit=None):
    if explicit:
        root = Path(explicit).expanduser().resolve()
        if not (root / "INVARIANTS.md").is_file():
            raise ValueError("--repo must identify the architecture repository, not a domain repo")
        return root, "explicit repository"
    for parent in SKILL.parents:
        if (parent / "INVARIANTS.md").is_file():
            return parent, "containing repository"
    snap = REF / "source-snapshot"
    if (snap / "INVARIANTS.md").is_file():
        return snap, "bundled snapshot (not live)"
    raise ValueError("No source repository; supply --repo or use a portable export")

def lookup(routes, query):
    q = normalized(query)
    if not q:
        return []
    terms = [normalized(t) for t in query.split() if normalized(t)]
    found = []
    for route in routes:
        score = 0
        if q == normalized(route["id"]):
            score += 100
        for key in route["keywords"] + [route["title"]]:
            k = normalized(key)
            if not k:
                continue
            if k == q:
                score += 12
            elif len(k) >= 2 and k in q:
                score += 5
            elif any(len(t) >= 2 and t in k for t in terms):
                score += 2
        if score:
            found.append((score, route))
    return [route for _, route in sorted(found, key=lambda x: (-x[0], x[1]["id"]))]

def md_cell(v):
    return str(v).replace("|", r"\|").replace("\n", " ")

def render_table(routes):
    text = [
        "# SkyLyn 研发速查表 / Quick reference",
        "",
        "由 routes.json 生成；不要手工改此表。查表不是规范或验收，按实际原文及版本判断。",
        "baseline = 冻结契约摘要；clarification = 含研究澄清；research = 研究方向/候选契约，均须读原文。",
        "",
        "| ID | 常见问题 | 责任 | 简答 | 依据 | 类型 |",
        "|---|---|---|---|---|---|",
    ]
    for r in routes:
        refs = [re.search(r"RM-\d+", s["path"]).group()
                for s in r["sources"] if re.search(r"RM-\d+", s["path"])]
        bases = ", ".join(r["invariants"] + refs)
        text.append("| " + " | ".join(map(md_cell, [r["id"],r["title"],r["owner"],r["answer"],bases,r["authority"]])) + " |")
    text += ["", "详细来源、关键词和关联案例见 routes.json；场景及 oracle 见 cases.json。",
             "找不到对应项时查正式规范及本地实现，不得据此推断设计者尚未回答。", ""]
    return "\n".join(text)

def validate(routes, cases, repo, check_table=True):
    errors = []
    rids = [r.get("id") for r in routes]
    cids = [c.get("id") for c in cases]
    if len(rids) != len(set(rids)):
        errors.append("Duplicate route ID")
    if len(cids) != len(set(cids)):
        errors.append("Duplicate case ID")
    invariant_text = (repo / "INVARIANTS.md").read_text(encoding="utf-8")
    def check_invariants(ids, label):
        for inv in ids:
            if not re.search(r"\b"+re.escape(inv)+r"\b", invariant_text):
                errors.append(f"{label}: missing invariant {inv}")
    for r in routes:
        label = r.get("id","?")
        for k in ("id","title","owner","answer","keywords","sources"):
            if not r.get(k): errors.append(f"{label}: missing {k}")
        if r.get("authority") not in {"baseline","clarification","research"}:
            errors.append(f"{label}: invalid authority")
        check_invariants(r.get("invariants",[]),label)
        for c in r.get("cases",[]):
            if c not in cids: errors.append(f"{label}: missing case {c}")
        for s in r.get("sources",[]):
            path = Path(s.get("path",""))
            if path.is_absolute() or ".." in path.parts or not (repo/path).is_file():
                errors.append(f"{label}: missing or invalid source {path}")
            if not s.get("locator") or s.get("authority") not in {"normative","research","governance","implementation-doc"}:
                errors.append(f"{label}: incomplete source metadata")
    for c in cases:
        label = c.get("id","?")
        for k in ("id","title","setup","oracle","variants","evidence_scope"):
            if not c.get(k): errors.append(f"{label}: missing {k}")
        if c.get("primary_route") not in rids:
            errors.append(f"{label}: unknown primary route")
        if c.get("status") not in {"PASS","FAIL","UNTESTED","BLOCKED","N/A"}:
            errors.append(f"{label}: invalid status")
        if c.get("status") in {"PASS","FAIL"} and not c.get("evidence_refs"):
            errors.append(f"{label}: PASS/FAIL requires evidence_refs")
        if c.get("status") in {"BLOCKED","N/A"} and not c.get("reason"):
            errors.append(f"{label}: missing reason")
        if c.get("evidence_scope") == "scenario-design" and c.get("status") in {"PASS","FAIL"}:
            errors.append(f"{label}: scenario-design cannot be PASS/FAIL")
        check_invariants(c.get("invariants",[]),label)
    if check_table and (REF/"QUICK-REFERENCE.md").read_text(encoding="utf-8") != render_table(routes):
        errors.append("Generated quick reference is stale; run render")
    return errors

def snapshot_errors(repo):
    manifest = REF / "source-manifest.json"
    if not manifest.exists():
        return []
    rows = json.loads(manifest.read_text(encoding="utf-8"))["sources"]
    errors = []
    for row in rows:
        p = repo / row["path"]
        if not p.is_file():
            errors.append(f"Source manifest: missing {row['path']}")
        elif hashlib.sha256(p.read_bytes()).hexdigest() != row["sha256"]:
            errors.append(f"Source manifest: changed {row['path']}; review references and refresh manifest")
    return errors


def build_catalog(repo):
    paths = ["CONFORMANCE.md","docs/research/RESEARCH-INDEX.md",
             "docs/research/POST-V2-DESIGN.md",
             "docs/research/DR-001-ENGINEERING-SUPPLEMENT.zh.md"]
    paths += [str(p.relative_to(repo).as_posix()) for p in sorted((repo/"docs/note").glob("SkyLyn-RM-*.md"))]
    rows = []
    pattern = re.compile(r"^\|\s*((?:DR-[QS]\d+|CAP-S\d+|Q\d+|R\d+-S\d+(?:[–-]\d+)?|S\d+|C-[A-Z]\d+|V-[A-Z0-9]+))(?=[\s|])")
    for path in paths:
        p=repo/path
        if not p.is_file():
            continue
        heading=""
        memo = re.search(r"RM-\d+",path)
        for line_no,line in enumerate(p.read_text(encoding="utf-8").splitlines(),1):
            if line.startswith("## "):
                heading=line[3:].strip()
            match=pattern.match(line)
            if match:
                ident=match.group(1)
                # Never merge historical Q and DR-Q or same Sxx from different memos.
                ns=memo.group() if memo else ("CONFORMANCE" if path=="CONFORMANCE.md" else
                      "DR-001" if "DR-001" in path else "research")
                rows.append({"id":ident,"namespace":ns,"source":path,"line":line_no,
                             "section":heading,"row":line.strip(),
                             "status":"SOURCE_POINTER_ONLY"})
    return {"schema_version":1,"description":"Source-table pointers; duplicates/ranges retained; not complete prose extraction or test results.","rows":rows}

def build_manifest(repo, routes, catalog):
    paths = {"ARCHITECTURE.md","CONTRACTS.md","INVARIANTS.md","INTERACTION.md",
             "L0-SDK.md","REFERENCE.md","CONFORMANCE.md","SHARING.zh.md",
             "docs/research/RESEARCH-INDEX.md","docs/research/POST-V2-DESIGN.md",
             "docs/research/DR-001-ENGINEERING-SUPPLEMENT.zh.md"}
    paths.update(s["path"] for r in routes for s in r["sources"])
    paths.update(p for p in ("SHARING.md","sharing/README.md","sharing/INDEX.md","CONTRIBUTION-SCHEMA.md") if (repo/p).is_file())
    paths.update(p.relative_to(repo).as_posix() for p in sorted((repo/"sharing/contributions").rglob("*.json")))
    paths.update(r["source"] for r in catalog["rows"])
    rows=[]
    for path in sorted(paths):
        p=repo/path
        if not p.is_file():
            raise ValueError(f"Missing source {path}")
        rows.append({"path":path,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()})
    return {"schema_version":1,"architecture":"v2.0",
            "description":"Content identity of reviewed sources, not normative provenance or a certification.",
            "sources":rows}

def json_write(path, obj):
    path.write_bytes((json.dumps(obj,ensure_ascii=False,indent=2)+"\n").encode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", help="SkyLyn architecture root")
    sub = parser.add_subparsers(dest="cmd",required=True)
    for name in ("lookup","show","case","catalog"):
        p = sub.add_parser(name)
        p.add_argument("query")
    sub.add_parser("render")
    sub.add_parser("validate")
    refresh = sub.add_parser("refresh", help="Regenerate derived navigation after source review")
    refresh.add_argument("--reviewed", action="store_true", required=True, help="Confirm the sources and route summaries were reviewed")
    args = parser.parse_args()
    try:
        repo, origin = find_repo(args.repo)
        routes, cases = load("routes.json")["routes"], load("cases.json")["cases"]
        print(f"Source: {origin} | {repo}",file=sys.stderr)
        if args.cmd == "refresh":
            if origin == "bundled snapshot (not live)":
                raise ValueError("Refresh must target a reviewed working repository, not the bundled snapshot")
            errors = validate(routes,cases,repo,False)
            if errors:
                print("\n".join(errors),file=sys.stderr)
                return 1
            catalog = build_catalog(repo)
            json_write(REF/"source-catalog.json",catalog)
            json_write(REF/"source-manifest.json",build_manifest(repo,routes,catalog))
            (REF/"QUICK-REFERENCE.md").write_bytes(render_table(routes).encode("utf-8"))
            print(f"Refreshed {len(catalog['rows'])} source table pointers; source review remains a human/agent responsibility")
            return 0
        if args.cmd == "render":
            (REF/"QUICK-REFERENCE.md").write_bytes(render_table(routes).encode("utf-8"))
            return 0
        if args.cmd == "validate":
            errors = validate(routes,cases,repo) + snapshot_errors(repo)
            if load("source-catalog.json") != build_catalog(repo):
                errors.append("Source catalog is stale; review and refresh")
            if errors:
                print("\n".join(errors),file=sys.stderr)
                return 1
            print(f"PASS: structural checks for {len(routes)} routes and {len(cases)} cases; no host conformance implied")
            return 0
        if args.cmd == "lookup":
            result = lookup(routes,args.query)[:8]
            if not result:
                print("No keyword match. Read the actual specification and local source.")
                return 0
        elif args.cmd == "catalog":
            rows = load("source-catalog.json")["rows"]
            q=normalized(args.query)
            result=[r for r in rows if q and (q == normalized(r["id"]) or q == normalized(r["namespace"]+":"+r["id"]) or q in normalized(r["row"]))]
            if not result:
                print("No matching table pointer; search the original documents.")
                return 0
        elif args.cmd == "show":
            result = [r for r in routes if r["id"] == args.query.upper()]
        else:
            result = [c for c in cases if c["id"] == args.query.upper()]
        if not result:
            print("Unknown ID",file=sys.stderr)
            return 2
        print(json.dumps(result,ensure_ascii=False,indent=2))
        drift = snapshot_errors(repo)
        if drift:
            print("WARNING: source drift; verify original text before relying on this index.",file=sys.stderr)
            print("\n".join(drift),file=sys.stderr)
        return 0
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"BLOCKED: {e}",file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
