"""Retrieval/metadata regression, not a test of actual AI adherence or Host behavior."""
import copy
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("decision_knowledge", SKILL/"scripts/knowledge.py")
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)


class DecisionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo, _ = k.find_repo()
        cls.routes = k.load("routes.json")["routes"]
        cls.mapping = k.load("decision-map.json")
        cls.index = k.load("decision-index.json")
        cls.by_key = {r["key"]: r for r in cls.index["records"]}

    def query(self, q, limit=10):
        return k.query_decisions(self.index,self.routes,q,limit)

    def test_generated_index_and_all_namespaces(self):
        self.assertEqual(self.index,k.build_decisions(self.repo,self.routes,self.mapping))
        self.assertEqual(len(self.by_key),len(self.index["records"]))
        for i in range(1,73):
            key = ("BASELINE" if i <= 63 else "POST-V2")+f":Q{i:02}"
            self.assertIn(key,self.by_key)
        for i in range(1,46):
            self.assertIn(f"DR-001:DR-Q{i:02}",self.by_key)
        self.assertIn("DR-001:DR-S01",self.by_key)
        for i in range(1,9):
            self.assertIn(f"DR-002:DR2-D{i:02}",self.by_key)
        self.assertEqual((SKILL/"references/DECISION-INDEX.md").read_text(),k.render_decisions(self.index))

    def test_exact_namespace_not_same_number(self):
        for q,key in [("Q43","BASELINE:Q43"),("DR-Q43","DR-001:DR-Q43"),
                      ("Q35","BASELINE:Q35"),("DR-Q35","DR-001:DR-Q35"),
                      ("DR2-D07","DR-002:DR2-D07"),("DR-002:DR2-D07","DR-002:DR2-D07")]:
            with self.subTest(q=q):
                result=self.query(q)
                self.assertEqual(result["result"],"EXACT_ID")
                self.assertEqual([r["key"] for r in result["returned"]],[key])

    def test_repeated_question_paraphrases(self):
        examples = [
            ("L1没有明确指示，L3可以自己决定吗","DR-001:DR-S01"),
            ("L1能力很差，L2能否否决上级？","BASELINE:Q46"),
            ("L1可不可以跨层控制L4？","DR-002:DR2-D02"),
            ("资源池是否必须保留最低预留量","DR-002:DR2-D04"),
            ("一个外星武器没有标签了怎么办","DR-002:DR2-D07"),
            ("L1是否必须使用政策引擎","DR-002:DR2-D08"),
            ("可不可以只接管载具的一部分能力","DR-002:DR2-D06"),
            ("是否所有层都必须模块化","DR-002:DR2-D05"),
            ("是否还要统一的Rust框架","POST-V2:Q69"),
            ("运行时学习经验可以吗","DR-001:DR-Q29"),
            ("can L1 use a procedural task?","DR-002:DR2-D08"),
            ("direct L1 to L4","DR-002:DR2-D02"),
            ("组合成熟度","DR-001:DR-Q26"),
        ]
        for q,key in examples:
            with self.subTest(q=q):
                self.assertEqual(self.query(q)["returned"][0]["key"],key)

    def test_old_answer_points_to_actual_correction(self):
        r=self.query("Q34")
        self.assertEqual(r["returned"][0]["status"],"QUALIFIED")
        self.assertIn("BASELINE:Q43",[x["key"] for x in r["related"]])
        self.assertIn("BASELINE:Q57",[x["key"] for x in r["related"]])
        r=self.query("Q41")
        self.assertIn("BASELINE:Q46",[x["key"] for x in r["related"]])

    def test_no_silent_approval_of_candidates(self):
        for key in ("DR-001:DR-Q26","DR-001:DR-Q27","DR-001:DR-Q43"):
            self.assertEqual(self.by_key[key]["status"],"PARTIAL_OR_OPEN")
        self.assertEqual(self.by_key["DR-001:DR-Q07"]["status"],"CONTEXT_ONLY")
        self.assertIn("候选",self.by_key["DR-002:DR2-D02"]["note"])
        self.assertIn("v2.0",self.by_key["DR-001:DR-Q29"]["note"])
        self.assertEqual(self.by_key["POST-V2:Q71"]["status"],"GOVERNANCE_DECISION")

    def test_open_list_not_confirmed_direction(self):
        r=k.query_decisions(self.index,self.routes,"",100,True)
        self.assertEqual(r["result"],"OPEN_RESEARCH_POINTERS")
        self.assertEqual(len(r["returned"]),7)
        self.assertTrue(all(x["status"] in {"PARTIAL_OR_OPEN","ENGINEERING_OPEN"} for x in r["returned"]))
        self.assertNotIn("DR-002:DR2-D07",[x["key"] for x in r["returned"]])

    def test_no_match_not_unresolved(self):
        r=self.query("#not-a-skylyn-concept-zzzz")
        self.assertEqual(r["result"],"NO_INDEX_MATCH")
        self.assertEqual(r["returned"],[])
        self.assertIn("not evidence",r["notice"])

    def test_report_when_truncated(self):
        r=self.query("资源池",limit=1)
        self.assertEqual(len(r["returned"]),1)
        self.assertEqual(r["more_matches"],r["total_matches"]-1)
        self.assertGreater(r["more_matches"],0)

    def test_gaps_or_invalid_metadata_fail_review(self):
        m=copy.deepcopy(self.mapping)
        m["groups"][0]["ids"].remove("Q46")
        with self.assertRaisesRegex(ValueError,"coverage changed"):
            k.build_decisions(self.repo,self.routes,m)
        m=copy.deepcopy(self.mapping)
        m["route_links"]["AUTH-01"].append("MISSING:Q01")
        with self.assertRaisesRegex(ValueError,"Unknown decision"):
            k.build_decisions(self.repo,self.routes,m)
        m=copy.deepcopy(self.mapping)
        m["qualifications"]["DR-002:DR2-D02"]["summary"]="invented answer"
        with self.assertRaisesRegex(ValueError,"cannot replace"):
            k.build_decisions(self.repo,self.routes,m)

    def test_unreviewed_numbered_source_answer_refused(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as d:
            temp=Path(d)
            for group in self.mapping["groups"]:
                p=temp/group["path"]
                p.parent.mkdir(parents=True,exist_ok=True)
                p.write_bytes((self.repo/group["path"]).read_bytes())
            p=temp/self.mapping["groups"][-1]["path"]
            p.write_text(p.read_text()+"\n| DR2-D99 | not reviewed |\n")
            with self.assertRaisesRegex(ValueError,"coverage changed"):
                k.build_decisions(temp,self.routes,self.mapping)

    def test_pending_request_is_reused_and_not_a_decision(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as d:
            temp=Path(d)
            for path in [g["path"] for g in self.mapping["groups"]] + ["docs/proposals/DECISION-REQUESTS.md"]:
                target=temp/path
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes((self.repo/path).read_bytes())
            path=temp/"docs/proposals/DECISION-REQUESTS.md"
            base=path.read_text()
            path.write_text(base+"\n| REQ-9876 | PENDING | fictional delta | DR-002:DR2-D02 | New conflict? | example proposal fixture | - |\n")
            index=k.build_decisions(temp,self.routes,self.mapping)
            found=k.query_decisions(index,self.routes,"DR2-D02")
            self.assertEqual(found["request_matches"][0]["status"],"PENDING")
            r=k.query_decisions(index,self.routes,"REQ-9876")
            self.assertEqual(r["result"],"REQUEST_ID")
            self.assertEqual(r["returned"][0]["answer_decisions"],[])
            r=k.query_decisions(index,self.routes,"",requests_only=True)
            self.assertIn("REQ-9876",[x["id"] for x in r["returned"]])
            path.write_text(path.read_text().replace("| PENDING | fictional delta","| ANSWERED | fictional delta"))
            with self.assertRaisesRegex(ValueError,"canonical answer"):
                k.build_decisions(temp,self.routes,self.mapping)
            path.write_text(path.read_text().replace("example proposal fixture | - |",
                                                     "example answer receipt fixture | DR-002:DR2-D02 |"))
            updated=k.build_decisions(temp,self.routes,self.mapping)
            r=k.query_decisions(updated,self.routes,"REQ-9876")
            self.assertEqual(r["returned"][0]["status"],"ANSWERED")
            self.assertEqual(r["returned"][0]["answer_decisions"],["DR-002:DR2-D02"])

    def test_cli_stale_or_inaccessible_source_is_blocked(self):
        # Target looks like an architecture repo but has incomplete/changed source bytes.
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as d:
            temp=Path(d)
            (temp/"INVARIANTS.md").write_text("not the pinned source")
            p=subprocess.run([sys.executable,str(SKILL/"scripts/knowledge.py"),
                              "--repo",str(temp),"decision","Q46"],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
            self.assertIn("source drift",p.stderr)
            self.assertNotIn("CONFIRMED_DIRECTION",p.stdout)

    def test_route_association_is_only_related(self):
        r=self.query("AUTH-02")
        self.assertIn("related",r["notice"])
        self.assertEqual(r["result"],"CANDIDATE_POINTERS")
        self.assertTrue(any("AUTH-02" in x["routes"] for x in r["returned"]))


if __name__ == "__main__":
    unittest.main()
