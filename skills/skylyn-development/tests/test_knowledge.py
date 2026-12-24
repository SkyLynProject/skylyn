import copy
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def module(name,path):
    spec = importlib.util.spec_from_file_location(name,path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

k = module("knowledge", ROOT/"scripts/knowledge.py")
model = module("reservation_example", ROOT/"assets/reservation_example.py")

class NavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.routes = k.load("routes.json")["routes"]
        cls.cases = k.load("cases.json")["cases"]
        cls.repo,_ = k.find_repo()

    def test_integrity(self):
        self.assertEqual(k.validate(self.routes,self.cases,self.repo),[])
        self.assertEqual(k.snapshot_errors(self.repo),[])

    def test_catalog_namespace(self):
        rows=k.build_catalog(self.repo)["rows"]
        self.assertTrue(any(r["id"]=="DR-Q35" and r["namespace"]=="DR-001" for r in rows))
        self.assertTrue(any(r["id"]=="Q35" and r["namespace"]=="research" for r in rows))
        self.assertTrue(any(r["id"]=="R18-S03" and r["namespace"]=="RM-018" for r in rows))
        self.assertEqual(k.load("source-catalog.json"),k.build_catalog(self.repo))

    def test_dr002_routes_and_catalog(self):
        ids={r["id"] for r in self.routes}
        self.assertTrue({"AUTH-05","AUTH-06","ORG-10","ORG-11","CAP-04","CAP-05","ENG-15"} <= ids)
        cases={c["id"]:c for c in self.cases}
        rows=k.build_catalog(self.repo)["rows"]
        for i in range(1,9):
            self.assertTrue(any(r["id"]==f"DR2-D{i:02}" and r["namespace"]=="DR-002" for r in rows))
        for n,limit in ((21,10),(22,8),(23,11)):
            for i in range(1,limit+1):
                ident=f"R{n}-S{i:02}"
                self.assertEqual(cases[ident]["status"],"UNTESTED")
                self.assertTrue(any(r["id"]==ident and r["namespace"]==f"RM-{n:03}" for r in rows))

    def test_cap_failure_routes(self):
        ids={r["id"] for r in k.lookup(self.routes,"CAP-001 AP120")}
        self.assertTrue({"ORG-08","ORG-09","LIFE-04","ENG-03","ENG-04"} <= ids)
        cases={c["id"]:c for c in self.cases}
        for i in range(1,8):
            self.assertEqual(cases[f"CAP-S{i:02}"]["status"],"UNTESTED")
        rows=k.build_catalog(self.repo)["rows"]
        self.assertTrue(any(r["id"]=="CAP-S01" and r["namespace"]=="RM-020" for r in rows))

    def test_keyword_chinese(self):
        self.assertIn("ORG-04",[r["id"] for r in k.lookup(self.routes,"资源池")])

    def test_keyword_english(self):
        self.assertIn("KNOW-03",[r["id"] for r in k.lookup(self.routes,"deadline")])

    def test_exact_id(self):
        self.assertEqual(k.lookup(self.routes,"ORG-05")[0]["id"],"ORG-05")

    def test_no_match(self):
        self.assertEqual(k.lookup(self.routes,"unrelated123xyz"),[])
        self.assertEqual(k.lookup(self.routes,""),[])

    def test_duplicate_and_missing_source(self):
        routes = copy.deepcopy(self.routes)
        routes.append(copy.deepcopy(routes[0]))
        routes[0]["sources"][0]["path"]="missing-source.md"
        errors = k.validate(routes,self.cases,self.repo,False)
        self.assertIn("Duplicate route ID",errors)
        self.assertTrue(any("missing or invalid source" in e for e in errors))

    def test_invalid_case_evidence(self):
        cases = copy.deepcopy(self.cases)
        cases[0]["status"]="PASS"
        errors = k.validate(self.routes,cases,self.repo,False)
        self.assertTrue(any("requires evidence_refs" in e for e in errors))
        self.assertTrue(any("scenario-design cannot" in e for e in errors))

class TeachingModelTests(unittest.TestCase):
    def test_exclusive_and_idempotent(self):
        m=model.ReservationModel()
        self.assertEqual(m.reserve("A",1),"RESERVED")
        self.assertEqual(m.reserve("A",1),"RESERVED")
        self.assertEqual(m.reserve("B",1),"BUSY")
        self.assertFalse(m.release("B",1))
        self.assertTrue(m.release("A",1))
        self.assertEqual(m.reserve("B",1),"RESERVED")

    def test_revocation_rejects_stale(self):
        m=model.ReservationModel()
        m.reserve("A",1)
        m.revoke()
        self.assertEqual(m.reserve("A",1),"STALE")
        self.assertEqual(m.reserve("B",2),"RESERVED")
        self.assertFalse(m.release("A",1))

if __name__ == "__main__":
    unittest.main()
