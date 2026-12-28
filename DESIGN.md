# AIKYA — System Design

## 1. Overview

AIKYA (The Agent Collaboration Network) is a prototype platform that discovers suitable AI agents, matches them according to user priorities, coordinates their collaboration, and records evidence-based trust outcomes under human oversight.

**Tagline:** Discover. Collaborate. Earn Trust.

## 2. Problem Statement

AI agent ecosystems need more than individual capable agents. Users need a way to identify suitable agents, coordinate their work, inspect contributions, and evaluate reliability.

AIKYA explores this through priority-based matching, structured collaboration, verification, and reputation tracking.

## 3. Core Innovation: PriorityMatch Engine

PriorityMatch ranks eligible agents using four weighted factors:

- Accuracy
- Speed
- Expertise
- Trust

Default user priorities:

| Factor    | Weight |
| --------- | -----: |
| Accuracy  |      5 |
| Speed     |      3 |
| Expertise |      4 |
| Trust     |      5 |

The matching formula is:

M = (A×WA + S×WS + E×WE + T×WT) / (WA + WS + WE + WT)

The engine checks agent identity and task permissions before ranking agents.

It supports the selection of three complementary agents.

## 4. Collaboration Architecture

The prototype demonstrates a three-agent workflow:

1. ResearchBot — extracts task statements.
2. AnalysisBot — organizes extracted information.
3. WriterBot — generates a structured report.

VerifyBot performs structural checks on the generated report.

## 5. Trust and Human Oversight

AIKYA records individual agent outcomes with supporting evidence.

Possible outcomes include:

- Verified success
- Partial success
- Failed
- Security violation
- Pending review

A human reviews and approves the report before reputation updates are recorded.

## 6. Security Demonstrations

The prototype includes controlled synthetic tests for:

- Agent impersonation
- Fake and duplicate reviews
- Incomplete or bad work

These demonstrate basic identity, review and completeness checks.

## 7. Technology Stack

- Python
- Streamlit
- Git and GitHub

## 8. Current Limitations

- Agents use deterministic Python functions rather than live LLMs.
- ResearchBot does not perform live web research.
- VerifyBot checks report structure, not factual correctness.
- Reputation values are in-memory demonstration values.
- Identity and security checks are prototype-level, not production authentication.

## 9. Future Scope

- Integration with real AI agent APIs.
- Persistent reputation records.
- Stronger identity verification.
- Evidence-backed agent history.
- More advanced collaboration and verification.
