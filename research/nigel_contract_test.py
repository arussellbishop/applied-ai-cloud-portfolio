"""AV-01 offline contract fixture, NOT the AIOS/AUT supervisor.

Checks minimum review-gate invariants with authored development events.
No workers, model calls, networking, production access or independent truth.
Run python3 nigel_contract_test.py. Integrate only via existing supervisor.
"""
import hashlib
import json
import unittest
from dataclasses import dataclass, field

def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()

@dataclass
class Gate:
    task: str
    contract: str
    max_revisions: int = 2
    attempt: int = 0
    state: str = "ASSIGNED"
    artifact: str = ""
    seen: dict = field(default_factory=dict)
    log: list = field(default_factory=list)

    def event(self, event_id, role, kind, attempt, artifact="", contract="", note=""):
        payload = (role, kind, attempt, artifact, contract, note)
        if event_id in self.seen:
            if self.seen[event_id] != payload:
                raise ValueError("event ID collision")
            return False  # replay has no effects
        if attempt != self.attempt:
            raise ValueError("stale attempt")
        if self.state in ("ACCEPTED", "ESCALATED"):
            raise ValueError("terminal state")
        if kind == "SUBMIT" and role == "worker" and self.state == "ASSIGNED":
            if not all(len(x) == 64 and all(c in "0123456789abcdef" for c in x)
                       for x in (artifact, contract)):
                raise ValueError("missing artifact or contract digest")
            if contract != self.contract:
                raise ValueError("task contract changed")
            self.artifact = artifact
            self.state = "SUBMITTED"
        else:
            if (artifact, contract) != (self.artifact, self.contract):
                raise ValueError("evidence binding mismatch")
            if role == "nigel" and kind in ("REJECT", "REVISE") and self.state == "SUBMITTED":
                if not note:
                    raise ValueError("actionable objection required")
                self.state = "CORRECTION" if attempt < self.max_revisions else "ESCALATED"
            elif role == "nigel" and kind == "PASS-BOUNDED" and self.state == "SUBMITTED":
                self.state = "VERIFY_PENDING"
            elif role == "nigel" and kind == "EXTERNAL-REVIEW-REQUIRED" and self.state == "SUBMITTED":
                self.state = "ESCALATED"
            elif role == "supervisor" and kind == "REASSIGN" and self.state == "CORRECTION":
                self.attempt += 1
                self.state = "ASSIGNED"
                self.artifact = ""
            elif role == "oracle" and kind in ("CHECK_PASS", "CHECK_FAIL") and self.state == "VERIFY_PENDING":
                if not note:
                    raise ValueError("verifier receipt required")
                self.state = "ACCEPTED" if kind == "CHECK_PASS" else "ESCALATED"
            else:
                raise ValueError("role or transition not authorised")
        self.seen[event_id] = payload
        self.log.append({"task": self.task, "event_id": event_id, "role": role,
                         "kind": kind, "attempt": attempt, "artifact_sha256": artifact,
                         "contract_sha256": contract, "note": note, "state_after": self.state})
        return True

class DevelopmentContractTests(unittest.TestCase):
    def setUp(self):
        self.a, self.c = digest("artifact"), digest("contract")
        self.g = Gate("AV-NIGEL-DEV-01", self.c)
    def e(self, ident, role, kind, n=0, a=None, note="receipt"):
        return self.g.event(ident, role, kind, n, self.a if a is None else a, self.c, note)
    def submit(self):
        self.e("s", "worker", "SUBMIT")
    def test_pass_requires_oracle(self):
        self.submit()
        self.e("p", "nigel", "PASS-BOUNDED")
        self.assertEqual(self.g.state, "VERIFY_PENDING")
        self.e("o", "oracle", "CHECK_PASS")
        self.assertEqual(self.g.state, "ACCEPTED")
    def test_worker_cannot_self_accept(self):
        self.submit()
        with self.assertRaises(ValueError):
            self.e("p", "worker", "PASS-BOUNDED")
    def test_nigel_cannot_act_as_oracle(self):
        self.submit()
        self.e("p", "nigel", "PASS-BOUNDED")
        with self.assertRaises(ValueError):
            self.e("o", "nigel", "CHECK_PASS")
    def test_oracle_fail_overrides_nigel(self):
        self.submit()
        self.e("p", "nigel", "PASS-BOUNDED")
        self.e("o", "oracle", "CHECK_FAIL")
        self.assertEqual(self.g.state, "ESCALATED")
    def test_duplicate_replay(self):
        self.submit()
        self.assertFalse(self.e("s", "worker", "SUBMIT"))
        self.assertEqual(len(self.g.log), 1)
    def test_event_collision(self):
        self.submit()
        with self.assertRaises(ValueError):
            self.e("s", "worker", "SUBMIT", a=digest("different"))
    def test_stale_review_rejected(self):
        self.submit()
        self.e("r", "nigel", "REVISE")
        self.e("q", "supervisor", "REASSIGN")
        self.e("s2", "worker", "SUBMIT", n=1)
        with self.assertRaises(ValueError):
            self.e("late", "nigel", "PASS-BOUNDED")
    def test_wrong_digest_rejected(self):
        self.submit()
        with self.assertRaises(ValueError):
            self.e("p", "nigel", "PASS-BOUNDED", a=digest("different"))
    def test_revision_cap(self):
        for i in range(3):
            self.e("s"+str(i), "worker", "SUBMIT", n=i)
            self.e("r"+str(i), "nigel", "REVISE", n=i)
            if i < 2:
                self.e("q"+str(i), "supervisor", "REASSIGN", n=i)
        self.assertEqual(self.g.state, "ESCALATED")
    def test_external_review_stops_loop(self):
        self.submit()
        self.e("x", "nigel", "EXTERNAL-REVIEW-REQUIRED")
        self.assertEqual(self.g.state, "ESCALATED")
    def test_no_actionable_objection(self):
        self.submit()
        with self.assertRaises(ValueError):
            self.e("r", "nigel", "REJECT", note="")
    def test_verifier_receipt_required(self):
        self.submit()
        self.e("p", "nigel", "PASS-BOUNDED")
        with self.assertRaises(ValueError):
            self.e("o", "oracle", "CHECK_PASS", note="")
    def test_initial_contract_cannot_be_substituted(self):
        with self.assertRaises(ValueError):
            self.g.event("s", "worker", "SUBMIT", 0, self.a, digest("easier"))
    def test_retry_contract_cannot_be_substituted(self):
        self.submit()
        self.e("r", "nigel", "REVISE")
        self.e("q", "supervisor", "REASSIGN")
        with self.assertRaises(ValueError):
            self.g.event("s2", "worker", "SUBMIT", 1, self.a, digest("easier"))
        self.e("s3", "worker", "SUBMIT", n=1)
        self.assertEqual(self.g.state, "SUBMITTED")
    def test_log_serialisable(self):
        self.submit()
        self.e("p", "nigel", "PASS-BOUNDED")
        self.assertEqual(len(json.loads(json.dumps(self.g.log))), 2)

if __name__ == "__main__":
    unittest.main(verbosity=2)
