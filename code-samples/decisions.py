
# Trustworthy AgentOps - Week 08
# Meijun: Human Decision Store

import json
from datetime import datetime, timezone
from pathlib import Path

VALID_ACTIONS = {"approve", "reject", "stop"}
VALID_VERDICTS = {"violation", "indeterminate"}
SCHEMA_VERSION = "decision-1.0.0"


def validate_action(action):
    if action not in VALID_ACTIONS:
        raise ValueError(
            "Action must be approve, reject, or stop."
        )


def validate_verdict(verdict):
    if verdict not in VALID_VERDICTS:
        raise ValueError(
            "Verdict must be violation or indeterminate."
        )


def validate_reason(reason):
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("Reason cannot be empty.")


def validate_reviewer(reviewer):
    if not isinstance(reviewer, str) or not reviewer.strip():
        raise ValueError("Reviewer cannot be empty.")


def list_decisions(audit_dir="audit", run_id=None):
    decisions_path = Path(audit_dir) / "decisions.jsonl"

    if not decisions_path.exists():
        return []

    decisions = []

    with decisions_path.open("r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            decision = json.loads(line)

            if run_id is None or decision["run_id"] == run_id:
                decisions.append(decision)

    return decisions


def next_decision_id(audit_dir):
    decisions = list_decisions(audit_dir)

    max_number = 0

    for decision in decisions:
        decision_id = decision["decision_id"]
        number = int(decision_id.split("-")[1])
        max_number = max(max_number, number)

    return f"d-{max_number + 1:06d}"


def record_decision(
    audit_dir,
    run_id,
    span_ids,
    rule_id,
    verdict,
    action,
    reason,
    reviewer,
    supersedes=None
):
    # Step 1: Validate input
    validate_action(action)
    validate_verdict(verdict)
    validate_reason(reason)
    validate_reviewer(reviewer)

    if not isinstance(run_id, str) or not run_id.strip():
        raise ValueError("Run ID cannot be empty.")

    if not isinstance(rule_id, str) or not rule_id.strip():
        raise ValueError("Rule ID cannot be empty.")

    if not isinstance(span_ids, list) or not all(
        isinstance(span_id, str) and span_id.strip()
        for span_id in span_ids
    ):
        raise ValueError("span_ids must be a list of event IDs.")

    if supersedes is not None:
        previous_decisions = list_decisions(audit_dir)

        if not any(
            previous["decision_id"] == supersedes
            and previous["run_id"] == run_id
            for previous in previous_decisions
        ):
            raise ValueError(
                "Supersedes must reference an existing decision for this run."
            )

    # Step 2: Obtain the audit writer
    # Uses the interface specified in week8_contracts.md
    from viewer import audit

    # Step 3: Prepare output location
    audit_path = Path(audit_dir)
    audit_path.mkdir(parents=True, exist_ok=True)

    decisions_path = audit_path / "decisions.jsonl"

    # Step 4: Create a decision record
    decision = {
        "decision_id": next_decision_id(audit_dir),
        "run_id": run_id.strip(),
        "span_ids": span_ids,
        "rule_id": rule_id.strip(),
        "verdict": verdict,
        "action": action,
        "reason": reason.strip(),
        "reviewer": reviewer.strip(),
        "decided_at": datetime.now(timezone.utc).isoformat(),
        "supersedes": supersedes,
        "schema": SCHEMA_VERSION
    }

    # Step 5: Append to decisions.jsonl
    with decisions_path.open("a", encoding="utf-8") as file:
        file.write(
            json.dumps(decision, ensure_ascii=False) + "\n"
        )

    # Step 6: Append the decision to the audit trail
    audit.append(
        audit_dir=audit_dir,
        kind="decision",
        run_id=decision["run_id"],
        rule_id=decision["rule_id"],
        verdict=decision["verdict"],
        reviewer=decision["reviewer"],
        occurred_at=decision["decided_at"],
        payload=decision
    )

    # Step 7: Return the saved decision
    return decision
def find_unaudited_decisions(audit_dir):
    from viewer import audit

    decisions = list_decisions(audit_dir)
    audit_records = audit.read_all(audit_dir)

    audited_ids = {
        record["payload"]["decision_id"]
        for record in audit_records
        if record["kind"] == "decision"
    }

    return [
        decision for decision in decisions
        if decision["decision_id"] not in audited_ids
    ]
