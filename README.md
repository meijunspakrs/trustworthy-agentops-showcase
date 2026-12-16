
# Trustworthy AgentOps

### AI Agent Reliability, Runtime Pipelines & AI Governance

**Senior Capstone Project | The University of Texas at Dallas | Fall 2026**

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


### 1. Runtime Pipeline & Automation

- Developed automated workflows connecting AI agent event
  generation, policy violation detection, and performance measurement.
- Supported systematic evaluation across 230 generated runs.
- Enabled reproducible execution through deterministic random seeds.
- Documented execution commands and runtime procedures.

### 2. Scalability & Performance Evaluation

- Supported scaling synthetic event generation to more than
  1,000 events.
- Evaluated runtime performance and resource usage.
- Verified generated data consistency using hash-based validation.
- Contributed to detector integration and scalability testing.

### 3. AI Governance & Rollback Mechanisms

- Designed record contracts to establish consistent system behavior.
- Implemented an action registry to distinguish reversible
  and irreversible actions.
- Designed append-only rollback records to preserve historical
  events without erasing audit history.
- Implemented separation-of-duties validation to prevent
  users from approving their own submitted actions.

### 4. Audit Logging & Decision Validation

- Implemented decision-recording and reason-validation functionality.
- Integrated structured audit logging for system events and decisions.
- Worked with hash-chain mechanisms to support tamper-evident
  audit integrity and traceability.
- Strengthened accountability through traceable human decisions
  and approval workflows.

### 5. Integration Testing & System Validation

- Developed and executed integration tests for system components.
- Validated interactions between runtime, decision, action,
  and audit modules.
- Conducted reproducibility verification and supported
  system-level debugging.
- Contributed to 101/101 passing tests and 91% overall
  team project test coverage.

### 6. Technical Documentation & Collaboration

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
