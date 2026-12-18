# Original contribution by Meijun Sparks.
# Selected from the Trustworthy AgentOps capstone project (PR #13).
# Test fixture identifiers have been anonymized for public sharing.
# Requires the original team's audit module, which is not included.
import tempfile
import unittest
from unittest.mock import patch

from viewer.decisions import (
    record_decision,
    list_decisions,
    find_unaudited_decisions,
)
from viewer import audit


class DecisionStoreTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.audit_dir = self.temp.name

    def create_decision(self, **overrides):
        params = {
            "audit_dir": self.audit_dir,
            "run_id": "demo_run_001",
            "span_ids": ["evt-example-1"],
            "rule_id": "R-03-approval-threshold",
            "verdict": "violation",
            "action": "reject",
            "reason": "Missing approval evidence",
            "reviewer": "Meijun",
        }
        params.update(overrides)
        return record_decision(**params)

    def test_decision_id(self):
        decision = self.create_decision()

        self.assertEqual(
            decision["decision_id"], "d-000001"
        )

    def test_decision_storage(self):
        decision = self.create_decision()
        saved = list_decisions(self.audit_dir)

        self.assertEqual(len(saved), 1)
        self.assertEqual(saved[0], decision)

    def test_list_decisions_by_run(self):
        self.create_decision()
        self.create_decision(run_id="demo_run_002")

        results = list_decisions(
            self.audit_dir, run_id="demo_run_001"
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["run_id"], "demo_run_001")
        self.assertEqual(
            list_decisions(self.audit_dir, "demo_run_missing"), []
        )

    def test_invalid_action(self):
        with self.assertRaises(ValueError):
            self.create_decision(action="delete")

        self.assertEqual(list_decisions(self.audit_dir), [])

    def test_empty_reason(self):
        with self.assertRaises(ValueError):
            self.create_decision(reason="   ")

        self.assertEqual(list_decisions(self.audit_dir), [])

    def test_empty_reviewer(self):
        with self.assertRaises(ValueError):
            self.create_decision(reviewer="   ")

        self.assertEqual(list_decisions(self.audit_dir), [])

    def test_invalid_verdict(self):
        with self.assertRaises(ValueError):
            self.create_decision(verdict="no_violation")

        self.assertEqual(list_decisions(self.audit_dir), [])

    def test_append_only_and_supersedes(self):
        first = self.create_decision()

        second = self.create_decision(
            action="approve",
            reason="Additional approval evidence reviewed",
            supersedes=first["decision_id"],
        )

        saved = list_decisions(self.audit_dir)

        self.assertEqual(len(saved), 2)
        self.assertEqual(first["decision_id"], "d-000001")
        self.assertEqual(second["decision_id"], "d-000002")
        self.assertEqual(
            second["supersedes"], first["decision_id"]
        )
        self.assertEqual(saved[0], first)
        self.assertEqual(saved[1], second)

    def test_invalid_supersedes(self):
        self.create_decision()

        with self.assertRaises(ValueError):
            self.create_decision(
                supersedes="d-999999"
            )

        self.assertEqual(
            len(list_decisions(self.audit_dir)), 1
        )

    def test_audit_integration(self):
        decision = self.create_decision()
        records = audit.read_all(self.audit_dir)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["kind"], "decision")
        self.assertEqual(records[0]["payload"], decision)
        self.assertEqual(records[0]["run_id"], "demo_run_001")

    def test_audit_hash(self):
        self.create_decision()
        records = audit.read_all(self.audit_dir)

        self.assertEqual(
            records[0]["hash"],
            audit.compute_hash(records[0])
        )
        self.assertEqual(
            records[0]["prev_hash"], audit.GENESIS
        )
        self.assertEqual(records[0]["seq"], 0)

    def test_hash_chain(self):
        first = self.create_decision()

        self.create_decision(
            action="approve",
            reason="New evidence reviewed",
            supersedes=first["decision_id"],
        )

        records = audit.read_all(self.audit_dir)

        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["seq"], 0)
        self.assertEqual(records[1]["seq"], 1)

        self.assertEqual(
            records[1]["prev_hash"],
            records[0]["hash"]
        )

        for record in records:
            self.assertEqual(
                record["hash"],
                audit.compute_hash(record)
            )

    def test_audit_failure_detection(self):
        with patch(
            "viewer.audit.append",
            side_effect=OSError("Simulated audit failure"),
        ):
            with self.assertRaises(OSError):
                self.create_decision()

        missing = find_unaudited_decisions(
            self.audit_dir
        )

        # Documents the current known consistency issue.
        self.assertEqual(len(missing), 1)
        self.assertEqual(
            missing[0]["decision_id"], "d-000001"
        )
        self.assertEqual(
            audit.read_all(self.audit_dir), []
        )

    def test_audit_recovery(self):
        with patch(
            "viewer.audit.append",
            side_effect=OSError("Simulated audit failure"),
        ):
            with self.assertRaises(OSError):
                self.create_decision()

        missing = find_unaudited_decisions(
            self.audit_dir
        )

        for decision in missing:
            audit.append(
                audit_dir=self.audit_dir,
                kind="decision",
                run_id=decision["run_id"],
                rule_id=decision["rule_id"],
                verdict=decision["verdict"],
                reviewer=decision["reviewer"],
                occurred_at=decision["decided_at"],
                payload=decision,
            )

        self.assertEqual(
            find_unaudited_decisions(self.audit_dir), []
        )

        saved = list_decisions(self.audit_dir)
        records = audit.read_all(self.audit_dir)

        self.assertEqual(
            saved,
            [r["payload"] for r in records
             if r["kind"] == "decision"]
        )

        self.assertTrue(
            all(
                r["hash"] == audit.compute_hash(r)
                for r in records
            )
        )

        # Running the missing-record check again
        # should not require another recovery.
        self.assertEqual(
            len(find_unaudited_decisions(self.audit_dir)),
            0
        )
        self.assertEqual(len(audit.read_all(self.audit_dir)), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
