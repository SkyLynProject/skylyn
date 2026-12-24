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
             "docs/research/DR-001-ENGINEERING-SUPPLEMENT.zh.md",
             "docs/research/DR-002-ENGINEERING-SUPPLEMENT.zh.md"]
    paths += [str(p.relative_to(repo).as_posix()) for p in sorted((repo/"docs/note").glob("SkyLyn-RM-*.md"))]
    rows = []
    pattern = re.compile(r"^\|\s*((?:DR2-[DAPM]\d+|DR-[QS]\d+|CAP-S\d+|Q\d+|R\d+-S\d+(?:[–-]\d+)?|S\d+|C-[A-Z]\d+|V-[A-Z0-9]+))(?=[\s|])")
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
                      "DR-001" if "DR-001" in path else "DR-002" if "DR-002" in path else "research")
                rows.append({"id":ident,"namespace":ns,"source":path,"line":line_no,
                             "section":heading,"row":line.strip(),
                             "status":"SOURCE_POINTER_ONLY"})
    return {"schema_version":1,"description":"Source-table pointers; duplicates/ranges retained; not complete prose extraction or test results.","rows":rows}

# Canonical decision answers are copied only by generation from reviewed rows.
# The metadata map adds status, aliases and relationship pointers, not a competing specification.
def build_decisions(repo, routes, mapping):
    records = {}
    route_ids = {r["id"] for r in routes}
    status_values = {"BASELINE_DIRECTION", "CONFIRMED_DIRECTION", "GOVERNANCE_DECISION",
                     "QUALIFIED", "PARTIAL_OR_OPEN", "CONTEXT_ONLY", "ENGINEERING_OPEN"}
    def source_lines(path):
        relative = Path(path)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"Invalid decision source {path}")
        return (repo / relative).read_text(encoding="utf-8").splitlines()

    def add(entry, line, text, reference=None):
        key = entry["namespace"] + ":" + entry["id"]
        if key in records:
            raise ValueError(f"Duplicate decision {key}")
        record = {k: entry[k] for k in ("namespace", "id", "status", "authority")}
        record.update(key=key, summary=text,
                      source={"path": entry["path"], "line": line},
                      source_reference=reference, aliases=[], related=[], routes=[])
        qualification = mapping.get("qualifications", {}).get(key, {})
        if set(qualification) - {"status", "note", "related"}:
            raise ValueError(f"Qualification cannot replace canonical source fields: {key}")
        record.update(qualification)
        if record["status"] not in status_values:
            raise ValueError(f"Invalid decision status {key}")
        record["aliases"] = mapping.get("aliases", {}).get(key, [])
        records[key] = record

    def table_rows(path):
        for i, line in enumerate(source_lines(path), 1):
            if line.startswith("|"):
                cells = [v.strip() for v in line.strip().strip("|").split("|")]
                if len(cells) >= 2:
                    yield i, cells

    expressions = {
        "BASELINE": r"Q[0-9]+", "POST-V2": r"Q[0-9]+",
        "DR-001": r"DR-[QS][0-9]+", "DR-002": r"DR2-D[0-9]+"
    }
    for group in mapping["groups"]:
        expected = set(group["ids"])
        if len(expected) != len(group["ids"]):
            raise ValueError(f"Duplicate mapped IDs: {group['path']}")
        # Do not silently omit new confirmed table rows in known canonical namespaces.
        pattern = group.get("id_pattern", expressions.get(group["namespace"]))
        rows = [(i, c) for i, c in table_rows(group["path"])
                if c[0] in expected or (pattern and re.fullmatch(pattern, c[0]))]
        actual = [cells[0] for _, cells in rows]
        if set(actual) != expected or len(actual) != len(expected):
            raise ValueError(f"Decision coverage changed in {group['path']}: mapping/source mismatch")
        for i, cells in rows:
            add({**group, "id": cells[0]}, i, cells[1], " | ".join(cells[2:]) or None)
    for entry in mapping.get("extra_rows", []):
        rows = [(i, c) for i, c in table_rows(entry["path"]) if c[0] == entry["label"]]
        if len(rows) != 1:
            raise ValueError(f"Expected one exact row for {entry['id']}")
        i, cells = rows[0]
        add(entry, i, cells[1], " | ".join(cells[2:]) or None)
    for entry in mapping.get("open_topics", []):
        rows = [(i, line.strip()) for i, line in enumerate(source_lines(entry["path"]), 1)
                if line.startswith(entry["prefix"])]
        if len(rows) != 1:
            raise ValueError(f"Expected one open-topic source for {entry['id']}")
        i, line = rows[0]
        add(entry, i, line)
    for metadata_key in ("qualifications", "aliases"):
        missing = set(mapping.get(metadata_key, {})) - set(records)
        if missing:
            raise ValueError(f"Unknown decision metadata keys: {sorted(missing)}")
    if set(mapping["route_links"]) != route_ids:
        raise ValueError("Decision route mapping must cover current routes (empty related list is allowed)")
    for route, keys in mapping["route_links"].items():
        if len(set(keys)) != len(keys):
            raise ValueError(f"Duplicate decision pointer in route {route}")
        for key in keys:
            if key not in records:
                raise ValueError(f"Unknown decision {key} in route {route}")
            records[key]["routes"].append(route)
    for key, record in records.items():
        if any(other not in records or other == key for other in record["related"]):
            raise ValueError(f"Invalid related decision in {key}")
    request_path = "docs/proposals/DECISION-REQUESTS.md"
    requests = []
    request_ids = set()
    def decision_ids(value):
        return [] if value == "-" else [part.strip() for part in value.split(",")]
    for line, cells in table_rows(request_path):
        ident = cells[0]
        if not re.fullmatch(r"REQ-[0-9]+", ident):
            continue
        if len(cells) != 7 or ident in request_ids:
            raise ValueError(f"Invalid or duplicate request {ident}")
        _, state, topic, prior, delta, locator, answer = cells
        previous, resolved = decision_ids(prior), decision_ids(answer)
        if state not in {"PENDING","ANSWERED","REJECTED","PAUSED","CANCELLED"}:
            raise ValueError(f"Invalid request status {ident}")
        if any(not x or x == "-" for x in (topic, delta, locator)):
            raise ValueError(f"Incomplete request {ident}")
        if any(key not in records for key in previous + resolved):
            raise ValueError(f"Request decision link unknown {ident}")
        if (state == "ANSWERED") != bool(resolved):
            raise ValueError(f"Only an answered request may link its canonical answer: {ident}")
        request_ids.add(ident)
        requests.append({"id": ident, "status": state, "topic": topic,
                         "prior_decisions": previous, "question": delta, "locator": locator,
                         "answer_decisions": resolved, "source": {"path": request_path, "line": line}})
    return {"schema_version": 1, "description":
            "Derived navigation of reviewed questions/directions and known open research. Not normative or implementation evidence.",
            "records": list(records.values()), "requests": requests}


def render_decisions(index):
    lines = ["# SkyLyn 决策索引 / Decision index",
             "", "由 decision-map.json 与原文生成；不要手工编辑。先读 Decision Workflow，"
             "并打开原文核对限制。问题索引不替代冻结规范；没有命中不证明问题未决定。", "",
             "| Decision ID | 状态 / Status | 原文摘要 / Source summary | 来源 / Locator | 限定与关联 / Limits |",
             "|---|---|---|---|---|"]
    for record in index["records"]:
        source = record["source"]
        locator = f"{source['path']}:{source['line']}"
        limits = "；".join(filter(None, [record.get("note"), ", ".join(record["related"])]))
        lines.append("| " + " | ".join(map(md_cell, [record["key"], record["status"],
                         record["summary"], locator, limits])) + " |")
    lines += ["", "## Shared decision requests / 待裁决登记",
              "Source: docs/proposals/DECISION-REQUESTS.md. These are coordination records, not answers.",
              "", "| ID | State | Topic | Prior decisions | Locator | Answer decisions |",
              "|---|---|---|---|---|---|"]
    for row in index["requests"]:
        lines.append("| " + " | ".join(map(md_cell, [row["id"], row["status"], row["topic"],
                         ", ".join(row["prior_decisions"]), row["locator"], ", ".join(row["answer_decisions"])])) + " |")
    if not index["requests"]:
        lines += ["", "No requests recorded in this register (not a claim that no engineering questions remain)."]
    return "\n".join(lines + ["", "See decision-index.json and original sources for authority and related routes.", ""])


def decision_term_match(query, term):
    """Chinese/mixed semantic phrases or whole ASCII token sequences, not arbitrary substrings."""
    if not query or not term:
        return False
    if re.search(r"[\u3400-\u9fff]", term):
        needle = normalized(term)
        return len(needle) >= 2 and needle in normalized(query)
    # Match a whole English word/phrase such as 'task', never 'task' inside 'not-a-skylyn'.
    q = re.findall(r"[a-z0-9]+", query.casefold())
    t = re.findall(r"[a-z0-9]+", term.casefold())
    return bool(t and sum(map(len, t)) >= 2 and
                any(q[i:i+len(t)] == t for i in range(len(q)-len(t)+1)))


def query_decisions(index, routes, query, limit=10, open_only=False, requests_only=False):
    records = index["records"]
    by_key = {r["key"]: r for r in records}
    q = normalized(query or "")
    requests = index.get("requests", [])
    if requests_only:
        return {"result": "REQUEST_REGISTER", "total_matches": len(requests),
                "returned": requests[:limit], "more_matches": max(0,len(requests)-limit),
                "notice": "Read the request's actual state and evidence; pending is neither approval nor rejection."}
    exact_request = [r for r in requests if q and normalized(r["id"]) == q]
    if exact_request:
        return {"result": "REQUEST_ID", "total_matches": len(exact_request),
                "returned": exact_request,
                "notice": "Reuse the registered request, read its actual state and any canonical answer."}

    def matching_requests(decision_keys):
        return [r for r in requests if set(r["prior_decisions"] + r["answer_decisions"]) & set(decision_keys)
                or (q and (q in normalized(r["topic"]) or decision_term_match(query, r["topic"])
                           or q in normalized(r["question"])))]
    if open_only:
        result = [r for r in records if r["status"] in {"PARTIAL_OR_OPEN", "ENGINEERING_OPEN"}]
        return {"result": "OPEN_RESEARCH_POINTERS", "total_matches": len(result),
                "returned": result[:limit], "more_matches": max(0, len(result)-limit),
                "notice": "Open engineering items are not automatically questions for the maintainer. Read source and inspect actual Host first."}
    exact = [r for r in records if q and q in {normalized(r["key"]), normalized(r["id"])}]
    if exact:
        # An exact ID is never drowned out by generic keyword matches.
        related = sorted({k for x in exact for k in x["related"]})
        return {"result": "EXACT_ID", "total_matches": len(exact), "returned": exact,
                "related": [by_key[k] for k in related],
                "request_matches": matching_requests([x["key"] for x in exact]),
                "notice": "Verify original source, authority, limits and related clarifications. This is not blanket implementation approval."}
    route_points = []
    for route in routes:
        if q == normalized(route["id"]):
            route_points.append((1000, route))
            continue
        matches = [len(normalized(term)) for term in route["keywords"] + [route["title"]]
                   if decision_term_match(query, term)]
        if matches:
            route_points.append((max(matches) + len(matches), route))
    route_points.sort(key=lambda pair: (-pair[0], pair[1]["id"]))
    matched_routes = [route for _, route in route_points[:5]]
    rank = {route["id"]: 5-i for i, route in enumerate(matched_routes)}
    hits = []
    for r in records:
        if r["status"] == "ENGINEERING_OPEN":
            # Open items are explicit; don't accidentally present them as accepted answers.
            continue
        aliases = r["aliases"]
        scores = [100 + len(normalized(a)) if normalized(a) == q else 40 + len(normalized(a))
                  for a in aliases if decision_term_match(query, a)]
        summary_score = 16 if len(q) >= 2 and decision_term_match(r["summary"], query) else 0
        route_score = max((rank.get(route, 0) for route in r["routes"]), default=0)
        score = max(scores, default=0) + summary_score + route_score
        if score:
            hits.append((score, r))
    hits.sort(key=lambda pair: (-pair[0], pair[1]["key"]))
    returned = [r for _, r in hits[:limit]]
    related_ids = sorted({key for record in returned for key in record["related"]}
                         - {record["key"] for record in returned})
    hints = [{"key": key, "status": by_key[key]["status"], "source": by_key[key]["source"]}
             for key in related_ids]
    notice = ("Lexical and route pointers only; partial/related hits may not answer this question. "
              "Read source and latest clarification. No match is not evidence of an unresolved question. "
              "Search primary documents and actual local implementation before asking.")
    return {"result": "CANDIDATE_POINTERS" if hits else "NO_INDEX_MATCH",
            "total_matches": len(hits), "more_matches": max(0, len(hits)-limit),
            "returned": returned, "related_pointers": hints,
            "request_matches": matching_requests([r["key"] for r in returned]),
            "route_hints": [{"id": r["id"], "title": r["title"], "sources": r["sources"]} for r in matched_routes],
            "notice": notice}


def build_manifest(repo, routes, catalog, decisions=None):
    paths = {"ARCHITECTURE.md","CONTRACTS.md","INVARIANTS.md","INTERACTION.md",
             "L0-SDK.md","REFERENCE.md","CONFORMANCE.md","SHARING.zh.md",
             "docs/research/RESEARCH-INDEX.md","docs/research/POST-V2-DESIGN.md",
             "docs/research/DR-001-ENGINEERING-SUPPLEMENT.zh.md"}
    paths.update(s["path"] for r in routes for s in r["sources"])
    paths.update(p for p in ("SHARING.md","sharing/README.md","sharing/INDEX.md","CONTRIBUTION-SCHEMA.md") if (repo/p).is_file())
    paths.update(p.relative_to(repo).as_posix() for p in sorted((repo/"sharing/contributions").rglob("*.json")))
    paths.update(r["source"] for r in catalog["rows"])
    if decisions:
        paths.update(r["source"]["path"] for r in decisions["records"])
        paths.add("docs/proposals/DECISION-REQUESTS.md")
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
    decision = sub.add_parser("decision", help="Find previously recorded answers before asking the maintainer")
    decision.add_argument("query", nargs="?")
    modes = decision.add_mutually_exclusive_group()
    modes.add_argument("--open", action="store_true", help="Known partial/open research (not a mandatory question list)")
    modes.add_argument("--requests", action="store_true", help="Shared request register, including actual pending states")
    decision.add_argument("--limit", type=int, default=10)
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
            decisions = build_decisions(repo, routes, load("decision-map.json"))
            json_write(REF/"decision-index.json", decisions)
            (REF/"DECISION-INDEX.md").write_bytes(render_decisions(decisions).encode("utf-8"))
            json_write(REF/"source-catalog.json",catalog)
            json_write(REF/"source-manifest.json",build_manifest(repo,routes,catalog,decisions))
            (REF/"QUICK-REFERENCE.md").write_bytes(render_table(routes).encode("utf-8"))
            print(f"Refreshed {len(catalog['rows'])} source table pointers, {len(decisions['records'])} decision/open pointers; source review remains a human/agent responsibility")
            return 0
        if args.cmd == "render":
            (REF/"QUICK-REFERENCE.md").write_bytes(render_table(routes).encode("utf-8"))
            return 0
        if args.cmd == "validate":
            errors = validate(routes,cases,repo) + snapshot_errors(repo)
            if load("source-catalog.json") != build_catalog(repo):
                errors.append("Source catalog is stale; review and refresh")
            decisions = build_decisions(repo, routes, load("decision-map.json"))
            if load("decision-index.json") != decisions or (REF/"DECISION-INDEX.md").read_text(encoding="utf-8") != render_decisions(decisions):
                errors.append("Decision index is stale; review sources and refresh")
            if errors:
                print("\n".join(errors),file=sys.stderr)
                return 1
            print(f"PASS: structural checks for {len(routes)} routes, {len(cases)} cases and {len(decisions['records'])} decision/open pointers; no host conformance implied")
            return 0
        if args.cmd == "decision":
            if not 1 <= args.limit <= 100 or (not args.open and not args.requests and not args.query):
                raise ValueError("decision requires a query, --open or --requests and a limit of 1–100")
            if not (REF/"source-manifest.json").is_file():
                raise ValueError("Decision index source manifest missing; use actual original sources")
            drift = snapshot_errors(repo)
            if drift:
                raise ValueError("Decision index source drift; read actual sources or reviewed matching snapshot: " + "; ".join(drift))
            decisions = build_decisions(repo, routes, load("decision-map.json"))
            if decisions != load("decision-index.json"):
                raise ValueError("Decision index stale; review and refresh, not silently apply old answers")
            result = query_decisions(decisions, routes, args.query, args.limit, args.open, args.requests)
            result.update(skill_revision=load("routes.json")["revision"], origin=origin)
            print(json.dumps(result, ensure_ascii=False, indent=2))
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
