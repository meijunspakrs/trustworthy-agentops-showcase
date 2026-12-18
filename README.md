
# Trustworthy AgentOps

### AI Agent Reliability, Runtime Pipelines & AI Governance

**Team Senior Capstone Project | UT Dallas | CS 4485 | Fall 2026**

This repository is a personal portfolio showcasing my individual
contributions to a collaborative senior capstone project.
It is not an official UT Dallas release.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![AI Governance](https://img.shields.io/badge/AI-Governance-8250DF?style=flat-square)
![Automated Testing](https://img.shields.io/badge/Automated-Testing-2EA44F?style=flat-square)

---

<table>
  <tr>
    <td align="center" width="33%">
      <h2>230</h2>
      Generated Runs
    </td>
    <td align="center" width="33%">
      <h2>101/101</h2>
      Passing Tests
    </td>
    <td align="center" width="33%">
      <h2>91%</h2>
      Overall Test Coverage
    </td>
  </tr>
</table>

*Testing results and coverage reflect overall team project outcomes.*

---

## Project Overview

Trustworthy AgentOps is a team-based senior capstone project focused on improving the reliability, transparency, and traceability of AI agent systems through automated detection, runtime monitoring, audit logging, and systematic evaluation.

This repository serves as a portfolio showcase highlighting my individual contributions to the project.

## Project Screenshots & Demo

The following screenshots are captured from the live
demonstration of our Trustworthy AgentOps senior capstone
project using synthetic contract-review data.

### 1. Runtime Pipeline & Monitoring Dashboard

![Runtime Dashboard](screenshots/01-runtime-dashboard.webp)

- Generated 1,154 synthetic events across 230 agent runs.
- Displayed 26 detector verdicts, including 23 violations,
  1 indeterminate case, and 2 incomplete traces.
- Supported runtime monitoring and systematic evaluation.

### 2. Rule-Based Policy Violation Detection

![Policy Violation](screenshots/02-policy-violation.webp)

The detector identifies policy violations and presents
structured evidence for human review.

This example demonstrates an approval-threshold violation
in a synthetic $250,000 contract with a missing approval
reference.

### 3. Human-in-the-Loop Decision Making

![Human Review](screenshots/03-human-review.webp)

- Supports approve, reject, and stop decisions.
- Requires a written justification from the reviewer.
- Preserves previous decisions for accountability
  and traceability.

### 4. Action Approval & Separation of Duties

![Action Approval](screenshots/04-action-approval.webp)

The action management workflow separates action submission
from approval.

A different person must approve the submitted action,
while the action registry identifies whether the action
is reversible.

### 5. Successful Rollback

![Rollback Success](screenshots/05-rollback-success.webp)

The system demonstrates successful rollback of a
reversible configuration action, displaying its before
and after states.

Rollback is recorded as a new event rather than
deleting or overwriting the original action history.

### 6. Action Lifecycle Management

![Action Lifecycle](screenshots/06-action-lifecycle.webp)

The system preserves action status, submitter and
approver information, and reversibility classification
throughout the action lifecycle.

The demonstration shows an action with a Rolled back
status while retaining its historical information.

### 7. Audit Logging & Decision Traceability

![Audit Traceability](screenshots/07-audit-traceability.webp)

The searchable audit viewer supports filtering by:

- Run ID
- Policy rule
- Reviewer
- Verdict
- Date range

This enables users to trace detector findings,
human decisions, and historical audit records.

### 8. Tamper-Evident Audit Verification

![Tamper Detection](screenshots/08-tamper-detection.webp)

The team demonstration verified the integrity of
257 audit records.

- Initial verification: PASSED.
- After intentional record modification: FAILED
  due to a record hash mismatch.
- After restoring the original record: PASSED.

This demonstrates the system's ability to detect
record modification through hash-based integrity checks.

---

**My contribution:** Runtime pipeline integration,
rollback mechanisms, action registry implementation,
separation-of-duties validation, decision recording,
audit integration, system testing, and technical
documentation.

**Project scope:** These screenshots demonstrate
collaborative team outcomes using synthetic data
in an academic prototype, not a production system.

---

## My Role

**Software Developer — Runtime Pipeline, AI Governance & System Validation**

As a member of Team 4, I contributed to the development of a trustworthy AI agent monitoring and governance system for the Legal Documents and Contracts domain.

My responsibilities included:

- Runtime pipeline development and automation
- Synthetic event generation and reproducibility verification
- Detector integration and performance evaluation
- Rollback mechanisms and action registry implementation
- Human approval and separation-of-duties validation
- Decision recording, reason validation, and audit integration
- Automated testing and system verification
- Technical documentation and schema consistency

## Technical Stack

| Category | Technologies & Methods |
|---|---|
| Programming | Python |
| Backend Development | FastAPI |
| Automation | PowerShell, CLI |
| Data Formats | JSON, JSONL |
| AI Governance | Policy Enforcement, Human-in-the-Loop |
| Safety Controls | Rollback, Action Registry, Separation of Duties |
| Testing | Unit Testing, Integration Testing, Regression Testing |
| Data Validation | Deterministic Seeds, Hash-Based Validation |
| Security & Reliability | SHA-256, Hash Chains, Append-Only Audit Logging |
| Performance Evaluation | Runtime Measurement, Scalability Testing |
| Version Control | Git, GitHub |
| Development Workflow | Feature Branches, Pull Requests, Code Review |
| Documentation | Markdown, Mermaid, Schema Specifications |


## Key Contributions

### 1. Fault Injection Testing & System Reliability

- Conducted fault injection testing and identified a
  decision/audit write-ordering bug.
- Developed 14 automated tests in Week 8, including
  failure-recovery checks.
- Added 15 additional automated tests in Week 11
  (PR #29), increasing overall code coverage from
  87% to 90%.
- Identified missing fault scenarios and improved
  detector output from 16 to 26 cases.
- Conducted integration testing, failure-recovery
  verification, and reproducibility checks.
- Verified 101 passing automated tests and 91%
  overall project code coverage following PR #35.

  
### 2. Runtime Pipeline & Automation

- Developed automated workflows connecting AI agent event
  generation, policy violation detection, and performance measurement.
- Supported systematic evaluation across 230 generated runs.
- Enabled reproducible execution through deterministic random seeds.
- Documented execution commands and runtime procedures.

### 3. Scalability & Performance Evaluation

- Supported scaling synthetic event generation to more than
  1,000 events.
- Evaluated runtime performance and resource usage.
- Verified generated data consistency using hash-based validation.
- Contributed to detector integration and scalability testing.

### 4. AI Governance & Rollback Mechanisms

- Designed record contracts to establish consistent system behavior.
- Implemented an action registry to distinguish reversible
  and irreversible actions.
- Designed append-only rollback records to preserve historical
  events without erasing audit history.
- Implemented separation-of-duties validation to prevent
  users from approving their own submitted actions.

### 5. Audit Logging & Decision Validation

- Implemented decision-recording and reason-validation functionality.
- Integrated structured audit logging for system events and decisions.
- Worked with hash-chain mechanisms to support tamper-evident
  audit integrity and traceability.
- Strengthened accountability through traceable human decisions
  and approval workflows.

### 6. Integration Testing & System Validation

- Developed and executed integration tests for system components.
- Validated interactions between runtime, decision, action,
  and audit modules.
- Conducted reproducibility verification and supported
  system-level debugging.
- Contributed to 101/101 passing tests and 91% overall
  team project test coverage.

### 7. Technical Documentation & Collaboration

- Authored record contracts and schema specifications.
- Documented the Schema Freeze Policy to maintain consistency
  across system components.
- Documented runtime procedures, testing workflows,
  and interface requirements.
- Collaborated with teammates through GitHub feature branches
  and pull requests.
- Contributed to the final project presentation and live system demo.

## Conceptual System Workflow

The following diagram provides a high-level overview of the
Trustworthy AgentOps architecture, including runtime monitoring,
AI governance, human oversight, auditability, and performance evaluation.

```mermaid
flowchart TD
    A[Synthetic Event Generation] --> B[Policy Detection Engine]
    B --> C[Verdict and Decision Records]
    C --> D[Human Approval Workflow]
    D --> E[Action Registry]
    E --> F[Action and Rollback Records]
    F --> G[Tamper-Evident Audit Log]
    G --> H[Viewer and Reporting]

    B --> I[Performance Measurement]
    I --> J[Evaluation Results]

    classDef contribution fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A
    classDef evaluation fill:#DCFCE7,stroke:#16A34A,color:#14532D

    class C,D,E,F,G contribution
    class I,J evaluation
```

The highlighted governance and audit components represent key
areas of my individual contributions within the team project.

This diagram illustrates conceptual relationships rather than
the exact execution sequence of the production pipeline.

## Human Approval & Rollback Workflow

The following conceptual workflow illustrates how human
oversight, separation of duties, action reversibility, and
append-only audit records support trustworthy rollback operations.

```mermaid
flowchart TD
    A[Action Submitted] --> B{Separate Approver?}
    B -->|No| C[Record Refusal]
    B -->|Yes| D[Human Review]
    D --> E{Approved?}
    E -->|No| C
    E -->|Yes| F[Action Registry Check]
    F --> G{Reversible Action?}
    G -->|No| H[Refuse Rollback]
    G -->|Yes| I[Execute Rollback]
    I --> J[Append New Rollback Event]
    J --> K[Tamper-Evident Audit History]
    C --> K
    H --> K

    classDef validation fill:#FEF3C7,stroke:#D97706,color:#78350F
    classDef governance fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A
    classDef refusal fill:#FEE2E2,stroke:#DC2626,color:#991B1B

    class B,E,G validation
    class D,F,I,J,K governance
    class C,H refusal
```

### Governance Principles

- Prevent users from approving their own submitted actions.
- Validate action reversibility before allowing rollback.
- Require meaningful reasons for recorded decisions.
- Preserve historical events through append-only records.
- Maintain traceability across decisions, actions, and refusals.

This diagram represents the conceptual rollback approval
workflow rather than an exact implementation-level sequence.

---

## Testing & Evaluation Results

### Quantitative Results

| Metric | Result |
|---|---:|
| Generated Agent Runs | 230 |
| Synthetic Event Generation | 1,000+ events |
| Passing Tests | 101/101 |
| Overall Project Test Coverage | 91% |

The test results and coverage represent overall team project
outcomes. My individual contributions included runtime
automation, integration testing, reproducibility verification,
decision validation, and governance controls.

### Testing Scope

| Testing Area | Purpose |
|---|---|
| Runtime Pipeline Testing | Validate interactions between event generation, detection, and measurement components |
| Scalability Testing | Evaluate system behavior with larger synthetic datasets |
| Reproducibility Testing | Verify consistent data generation using deterministic seeds |
| Governance Validation | Validate rollback rules and separation-of-duties controls |
| Decision Validation | Verify decision records and reason-validation functionality |
| Audit Integration | Validate structured audit records and traceability |
| Integration Testing | Verify interactions between system components |
| Regression Testing | Detect unintended behavior changes following system updates |

### Reproducibility Verification

The synthetic event generation workflow supported reproducible
execution using deterministic random seeds.

A representative execution command was:

```bash
python generate_agent_runs.py \
  --seed 20260925 \
  --out data/dev_runtime_test \
  --runs 230
```

Hash-based validation was used to verify generated data
consistency across reproducible executions.

This command is provided as an illustrative example from the
original team project. The original implementation is not
included in this public portfolio repository.

### Evaluation Principles

- Maintain reproducible testing environments.
- Separate development data from held-out evaluation data.
- Report measured results transparently, including limitations.
- Avoid modifying evaluation data to artificially improve metrics.
- Use integration and regression tests to support system reliability.

---

## System Limitations

### 1. Synthetic Data vs. Real-World Scenarios

Synthetic datasets provide controlled and reproducible testing
environments. However, they cannot fully represent the complexity,
ambiguity, and unexpected behavior of real-world AI systems.

Additional real-world evaluation would be necessary before
production deployment.

### 2. Rule-Based Policy Detection

Rule-based detection depends on predefined policies and
validation criteria.

Previously unseen violation patterns or ambiguous scenarios
may require additional rules, contextual analysis, or human review.

### 3. Audit Integrity

Hash-chain mechanisms improve tamper detection but cannot
independently guarantee that trailing records have not been deleted.

Audit anchoring and protected storage are important complementary
controls for strengthening integrity verification.

### 4. Rollback Constraints

Not every action is reversible.

The system must distinguish reversible and irreversible actions
and reject unsupported rollback operations rather than provide
a misleading guarantee of recovery.

### 5. Test Coverage vs. Real-World Reliability

Passing automated tests and achieving high test coverage
provide evidence of software quality within the tested scope.

However, they do not guarantee complete policy detection,
production readiness, or the absence of software defects.

### Future Improvements

- Expand evaluation using diverse real-world scenarios.
- Improve detection of previously unseen policy violations.
- Strengthen automated regression testing.
- Enhance performance monitoring and reporting dashboards.
- Explore additional AI agent evaluation techniques.
- Strengthen production-oriented security and deployment controls.

---

## Engineering Focus

- AI Agent Reliability
- Runtime Monitoring
- Reproducibility
- Audit Integrity
- Automated Testing
- System Integration
- Performance Evaluation
- Software Engineering Best Practices

## What I Learned

Through this project, I strengthened my understanding of:

- Designing reliable and testable software systems
- Building reproducible data-processing pipelines
- Evaluating system performance and scalability
- Implementing structured audit mechanisms
- Collaborating in a multi-developer engineering environment

## Repository Notice

The original project repository is private.

This portfolio repository is intended to showcase my individual contributions and professional experience. It does not contain confidential team source code, proprietary datasets, or restricted project materials.

## Author

**Meijun Sparks**

Computer Science Undergraduate  
The University of Texas at Dallas

[GitHub Profile](https://github.com/meijunspakrs)
