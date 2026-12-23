# SPDX-License-Identifier: Apache-2.0
"""Independent, deliberately tiny teaching examples for 工程化参考.md.

A fictional maintenance workshop; not a game simulator, implementation of
SkyLyn's runtime, upstream port, or host conformance test. Topic provenance:
T02 (rule/context knowledge), T03 (bounded search), T04/T07 (joint resource
feasibility), T01/T10 (authorization and historical effect accounting).
Run: python -m unittest discover -s docs/research/verification -p engineering_reference_examples.py -v
"""
from dataclasses import dataclass
import unittest


@dataclass(frozen=True)
class Reading:
    revision: int
    permitted_value: bool | None


def known_under(reading: Reading, current_revision: int) -> bool | None:
    """False is an observed false; None is unknown or stale."""
    return reading.permitted_value if reading.revision == current_revision else None


def examine_slots(slots: tuple[str, ...], checks: dict[str, bool | None], budget: int):
    """Return all positive findings in the inspected prefix, and what remains."""
    if budget < 0 or len(set(slots)) != len(slots):
        raise ValueError("invalid work list or budget")
    inspected = slots[:budget]
    accepted = tuple(slot for slot in inspected if checks.get(slot) is True)
    unknown = tuple(slot for slot in inspected if checks.get(slot) is None)
    return accepted, unknown, slots[len(inspected):]


@dataclass(frozen=True)
class Claim:
    job: str
    unpaid_units: int


def remaining_stock(balance: int, approved: tuple[Claim, ...],
                    native_unpaid: tuple[Claim, ...]) -> int:
    """One toy balance convention: inventory excludes payments already made.

    A matching job ID describes the same obligation (not just a similar name);
    only matching amounts are accepted here. Mismatched amounts are refused
    rather than guessed. This is not a general resource manager.
    """
    def by_job(claims: tuple[Claim, ...]) -> dict[str, int]:
        result = {}
        for claim in claims:
            if not claim.job or claim.job in result or claim.unpaid_units < 0:
                raise ValueError("invalid or duplicate obligation")
            result[claim.job] = claim.unpaid_units
        return result

    if balance < 0:
        raise ValueError("invalid balance")
    local = by_job(approved)
    native = by_job(native_unpaid)
    if any(local[job] != native[job] for job in local.keys() & native.keys()):
        raise ValueError("unreconciled obligation")
    union = local | native
    return balance - sum(union.values())  # negative means overcommitted


@dataclass(frozen=True)
class Assignment:
    worker: str
    start: int
    end: int


def no_exclusive_overlap(assignments: tuple[Assignment, ...]) -> bool:
    """A single worker cannot occupy two distinct half-open intervals at once."""
    if any(a.start >= a.end for a in assignments):
        raise ValueError("empty or reversed interval")
    for i, a in enumerate(assignments):
        for b in assignments[:i]:
            if a.worker == b.worker and max(a.start, b.start) < min(a.end, b.end):
                return False
    return True


@dataclass(frozen=True)
class Request:
    identity: str
    grant_revision: int


def may_submit(request: Request, current_grant_revision: int, granted: bool) -> bool:
    """Only the toy authorization check; not a claim of host admission."""
    return granted and request.grant_revision == current_grant_revision


def credit_observed_effect(submitted: set[str], credited: set[str],
                           observed_identity: str) -> bool:
    """Credit a trusted observed effect once under its recorded identity."""
    if observed_identity not in submitted or observed_identity in credited:
        return False
    credited.add(observed_identity)
    return True


class WorkshopExamples(unittest.TestCase):
    def test_false_is_not_unknown_or_stale(self):
        self.assertIs(known_under(Reading(7, False), 7), False)
        self.assertIsNone(known_under(Reading(7, False), 8))
        self.assertIsNone(known_under(Reading(8, None), 8))

    def test_bounded_query_keeps_all_discovered_candidates(self):
        result = examine_slots(("north", "east", "upper", "west"),
                               {"north": True, "east": True, "west": False}, 3)
        self.assertEqual(result, (("north", "east"), ("upper",), ("west",)))

    def test_zero_budget_is_not_proof_of_no_solution(self):
        self.assertEqual(examine_slots(("bench",), {"bench": True}, 0),
                         ((), (), ("bench",)))

    def test_native_and_local_obligation_not_counted_twice(self):
        self.assertEqual(remaining_stock(73, (Claim("repair", 19), Claim("inspect", 8)),
                                         (Claim("repair", 19),)), 46)

    def test_unknown_overlap_is_not_guessed(self):
        with self.assertRaises(ValueError):
            remaining_stock(73, (Claim("repair", 19),), (Claim("repair", 17),))

    def test_individually_valid_intervals_can_conflict_jointly(self):
        a, b = Assignment("mechanic", 2, 7), Assignment("mechanic", 6, 9)
        self.assertTrue(no_exclusive_overlap((a,)))
        self.assertTrue(no_exclusive_overlap((b,)))
        self.assertFalse(no_exclusive_overlap((a, b)))
        self.assertTrue(no_exclusive_overlap((a, Assignment("mechanic", 7, 9))))

    def test_revocation_rejects_new_submission_not_observed_history(self):
        earlier = Request("order-a", 4)
        self.assertTrue(may_submit(earlier, 4, True))
        self.assertFalse(may_submit(earlier, 5, True))
        credited: set[str] = set()
        self.assertTrue(credit_observed_effect({"order-a"}, credited, "order-a"))
        self.assertFalse(credit_observed_effect({"order-a"}, credited, "order-a"))
        self.assertFalse(credit_observed_effect({"order-a"}, credited, "unknown"))


if __name__ == "__main__":
    unittest.main()
