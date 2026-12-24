"""DR-002 teaching model, not SDK or host integration. Python 3 stdlib.
Run: python docs/research/verification/dr002_contract_examples.py
All state is synthetic; no clock, networking, world access or native submissions.
"""
from dataclasses import dataclass
from fractions import Fraction
from itertools import count
import unittest


class Control:
    """One actor's issuer generation; acceptance and effect accounting separate."""
    def __init__(self):
        self.granted = True
        self.issuer = "L3"
        self.epoch = 0
        self.task = "persistent-task"
        self.pending = set()
        self.effects = set()
        self.ids = count()

    def transfer(self, issuer):
        if not self.granted:
            raise PermissionError("grant required")
        self.epoch += 1
        self.issuer = issuer
        return self.epoch

    def revoke(self):
        self.granted = False
        self.epoch += 1

    def submit(self, issuer, epoch):
        if not self.granted or (issuer, epoch) != (self.issuer, self.epoch):
            return None
        op = next(self.ids)
        self.pending.add(op)
        return op

    def observe(self, op):
        if op not in self.pending:
            return False
        self.pending.remove(op)
        self.effects.add(op)
        return True


@dataclass(frozen=True)
class Policy:
    target: int
    dedicated: int
    maximum: int

    def __post_init__(self):
        if not 0 <= self.dedicated <= self.target <= self.maximum:
            raise ValueError("incoherent quantities")


def ratio_policy(total, minimum, normal, maximum):
    """Illustrative explicit choice: ceil min, nearest target, floor max."""
    lo = -(-total * minimum // 1)
    hi = total * maximum // 1
    if lo > hi:
        return None  # infeasible: no forced reservation
    target = min(hi, max(lo, round(total * normal)))
    return Policy(target, lo, hi)


class Pool:
    """L2's synthetic ledger: one active lease per member; no physical promise."""
    def __init__(self, policy, members, fixed_dedicated=()):
        self.policy = policy
        self.members = frozenset(members)
        self.dedicated = frozenset(fixed_dedicated)
        if not self.dedicated <= self.members:
            raise ValueError("fixed identity unavailable")
        if len(self.dedicated) != policy.dedicated:
            raise ValueError("explicit dedicated selection required in this example")
        self.leases = {}
        self.ready = set(members)

    def claim(self, member, task, role):
        if member not in self.ready or member in self.leases:
            return False
        if member in self.dedicated and role != "transport":
            return False
        self.leases[member] = task
        return True


@dataclass(frozen=True)
class Recipe:
    identifier: str
    requires: frozenset
    produces: str


@dataclass(frozen=True)
class Module:
    identifier: str
    version: int
    dependencies: tuple
    recipes: tuple


class Registry:
    """Explicit registration, all-or-nothing publication, immutable query snapshot."""
    def __init__(self):
        self.snapshot = (0, ())

    def publish(self, modules):
        mods = {m.identifier: m for m in modules}
        if len(mods) != len(modules):
            raise ValueError("duplicate module")
        for m in modules:
            for key, version in m.dependencies:
                if key not in mods or mods[key].version != version:
                    raise ValueError("missing or incompatible dependency")
        recipes = tuple(r for m in modules for r in m.recipes)
        if len({r.identifier for r in recipes}) != len(recipes):
            raise ValueError("duplicate tool")
        self.snapshot = (self.snapshot[0] + 1, recipes)

    def compose(self, initial, target, budget):
        """Toy monotonic symbolic search. No consumable/time/concurrency model."""
        version, recipes = self.snapshot
        recipes = tuple(sorted(recipes, key=lambda r: r.identifier))
        queue = [(frozenset(initial), ())]
        candidates = []
        steps = 0
        while queue and steps < budget:
            facts, path = queue.pop(0)
            steps += 1
            if target in facts:
                candidates.append(path)
                continue
            for r in recipes:
                if r.requires <= facts and r.produces not in facts:
                    queue.append((facts | {r.produces}, path + (r.identifier,)))
        # Exhaustion is about this registered subset, not the world's legality.
        return version, tuple(candidates), bool(queue)


class ScopedControl:
    """Teaching fixture: only declared real conflict domains can coexist.

    Domain mapping is an input, not an inference from a game's skill names.
    No real authority or host behavior is simulated here.
    """
    def __init__(self, domains):
        self.domains = dict(domains)
        self.owners = {domain: ("L3", 0) for domain in self.domains.values()}

    def transfer(self, port, issuer):
        group = self.domains[port]
        _, version = self.owners[group]
        self.owners[group] = (issuer, version + 1)
        return version + 1

    def may_issue(self, port, issuer, generation):
        return self.owners[self.domains[port]] == (issuer, generation)


@dataclass(frozen=True)
class SemanticView:
    """An evidence-bound projection, not a second physical object."""
    object_id: str
    revision: int
    facts: tuple  # (semantic ID, value); semantic ID includes unit/meaning
    unknowns: frozenset = frozenset()
    classification: tuple = ()

    def query(self, semantic, depends_on=()):
        if self.unknowns.intersection(depends_on):
            return "UNKNOWN", None
        facts = dict(self.facts)
        if semantic not in facts:
            return "UNSUPPORTED", None
        return "KNOWN", facts[semantic]


class TaskLedger:
    """Minimal identity deduplication independent of the author's tool."""
    def __init__(self):
        self.tasks = {}

    def accept(self, task_id, fixed_steps, source):
        value = tuple(fixed_steps)
        if task_id in self.tasks:
            if self.tasks[task_id][0] != value:
                raise ValueError("task revision must be reconciled")
            return False
        self.tasks[task_id] = (value, source)
        return True


class ContractExamples(unittest.TestCase):
    def test_direct_control_is_optional_scoped_handoff(self):
        a, b = Control(), Control()
        first = a.submit("L3", 0)
        epoch = a.transfer("L1")
        self.assertIsNone(a.submit("L3", 0))
        self.assertIsNotNone(a.submit("L1", epoch))
        self.assertIsNotNone(b.submit("L3", 0))
        self.assertTrue(a.observe(first))
        self.assertEqual(a.task, "persistent-task")
        new = a.transfer("L3")
        self.assertIsNotNone(a.submit("L3", new))

    def test_revocation_does_not_erase_effects(self):
        a = Control()
        epoch = a.transfer("L1")
        op = a.submit("L1", epoch)
        a.revoke()
        self.assertIsNone(a.submit("L1", epoch))
        self.assertTrue(a.observe(op))
        self.assertFalse(a.observe(op))
        with self.assertRaises(PermissionError):
            a.transfer("L3")

    def test_ratio_explicit_rounding_and_impossibility(self):
        args = tuple(Fraction(v, 100) for v in (5, 10, 15))
        self.assertEqual(ratio_policy(100, *args), Policy(10, 5, 15))
        self.assertIsNone(ratio_policy(1, *args))

    def test_fixed_pool_and_expansion(self):
        members = tuple(range(8))
        p = Pool(Policy(8, 4, 16), members, range(4))
        self.assertFalse(p.claim(0, "guard", "defense"))
        self.assertTrue(p.claim(0, "trip", "transport"))
        self.assertTrue(p.claim(4, "guard", "defense"))
        # New L1 quantity after a separately authorized observation; no procurement.
        self.assertEqual(Policy(16, 4, 16).target, 16)
        self.assertEqual(len(p.members), 8)

    def test_zero_reservation_and_no_double_allocation(self):
        p = Pool(Policy(4, 0, 4), range(4))
        for member in range(4):
            self.assertTrue(p.claim(member, "raid", "defense"))
        self.assertFalse(p.claim(0, "trip", "transport"))
        self.assertEqual(len(p.leases), 4)

    def test_fixed_identity_unavailable(self):
        with self.assertRaises(ValueError):
            Pool(Policy(4, 1, 4), range(3), [9])

    def test_capacity_is_not_readiness(self):
        p = Pool(Policy(4, 0, 4), range(4))
        p.ready.remove(3)
        self.assertFalse(p.claim(3, "trip", "transport"))
        self.assertEqual(len(p.members), 4)

    def test_coupled_ports_are_not_split_by_label(self):
        c = ScopedControl({"move": "body", "interact": "body"})
        epoch = c.transfer("move", "L1")
        self.assertTrue(c.may_issue("move", "L1", epoch))
        self.assertFalse(c.may_issue("interact", "L3", 0))

    def test_independent_ports_allow_scoped_handoff(self):
        c = ScopedControl({"left": "left-control", "right": "right-control"})
        epoch = c.transfer("left", "L1")
        self.assertTrue(c.may_issue("left", "L1", epoch))
        self.assertTrue(c.may_issue("right", "L3", 0))
        # Shared state would require a separate real coordinator; not modeled.

    def test_unknown_label_and_effects_preserve_known_dimensions(self):
        v = SemanticView("novel-device", 1, (("cost:credits", 7),),
                         frozenset({"novel-effect"}))
        self.assertEqual(v.query("cost:credits"), ("KNOWN", 7))
        self.assertEqual(v.query("cost:credits", ["novel-effect"]),
                         ("UNKNOWN", None))
        self.assertEqual(v.query("runtime:seconds"), ("UNSUPPORTED", None))

    def test_views_not_extra_objects_or_semantics(self):
        simple = SemanticView("device", 2, (("cost:credits", 7),))
        enriched = SemanticView("device", 2, (("cost:credits", 7),),
                                classification=("artisan-tool",))
        other = SemanticView("other", 2, (("cost:material-units", 7),))
        self.assertEqual(simple.query("cost:credits"), enriched.query("cost:credits"))
        self.assertEqual(len({(v.object_id, v.revision) for v in [simple, enriched]}), 1)
        self.assertEqual(other.query("cost:credits"), ("UNSUPPORTED", None))

    def test_direct_and_composed_tasks_share_one_commitment(self):
        ledger = TaskLedger()
        steps = ("prepare", "deliver")
        self.assertTrue(ledger.accept("T1", steps, "L1-direct"))
        self.assertFalse(ledger.accept("T1", steps, "L0-composed"))
        with self.assertRaises(ValueError):
            ledger.accept("T1", ("different-step",), "L1-direct")
        self.assertEqual(len(ledger.tasks), 1)

    def setUp(self):
        self.base = Module("base", 1, (), (
            Recipe("make-board", frozenset({"wood"}), "board"),
            Recipe("saw-board", frozenset({"wood", "saw"}), "board"),
        ))
        self.extra = Module("workshop", 1, (("base", 1),), (
            Recipe("make-crate", frozenset({"board"}), "crate"),
        ))
        self.registry = Registry()
        self.registry.publish([self.base])

    def test_new_known_module_no_consumer_changes(self):
        r = self.registry
        self.assertEqual(r.compose({"wood"}, "crate", 10)[1], ())
        r.publish([self.base, self.extra])
        self.assertEqual(r.compose({"wood"}, "crate", 10)[1],
                         (("make-board", "make-crate"),))

    def test_atomic_invalid_module_and_duplicates(self):
        r = self.registry
        before = r.snapshot
        for modules in ([self.extra], [self.base, self.base],
                        [self.base, Module("duplicate", 1, (), self.base.recipes)]):
            with self.assertRaises(ValueError):
                r.publish(modules)
            self.assertEqual(r.snapshot, before)

    def test_multiple_candidates_and_budget(self):
        r = self.registry
        r.publish([self.base, self.extra])
        _, candidates, partial = r.compose({"wood", "saw"}, "crate", 4)
        self.assertEqual(len(candidates), 1)
        self.assertTrue(partial)
        _, all_candidates, partial = r.compose({"wood", "saw"}, "crate", 20)
        self.assertEqual(len(all_candidates), 2)
        self.assertFalse(partial)

    def test_unknown_and_changed_precondition(self):
        r = self.registry
        r.publish([self.base, self.extra])
        self.assertEqual(r.compose(set(), "crate", 20)[1], ())
        self.assertEqual(r.compose({"wood"}, "unknown-mechanism", 20)[1], ())

    def test_version_and_queries_do_not_mutate_snapshot(self):
        r = self.registry
        before = r.snapshot
        old = r.compose({"wood"}, "board", 5)
        self.assertEqual(r.snapshot, before)
        r.publish([self.base, self.extra])
        self.assertNotEqual(old[0], r.snapshot[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
