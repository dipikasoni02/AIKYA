# 🤝 AIKYA — The Agent Collaboration Network

### Discover. Collaborate. Earn Trust.

AIKYA is a Python-based prototype that demonstrates how AI agents can be discovered, matched, coordinated, and evaluated through evidence-based trust and human oversight.

## 💡 The Problem

As AI agent ecosystems grow, users need more than individual agents. They need a way to identify suitable agents, coordinate their work, inspect contributions, and evaluate reliability.

AIKYA explores a structured solution to this challenge.

## 🚀 Our Innovation: PriorityMatch Engine

Unlike simple agent selection, AIKYA ranks eligible agents according to user-defined priorities.

It considers:

- Accuracy
- Speed
- Expertise
- Trust

Default weights:

| Priority  | Weight |
| --------- | -----: |
| Accuracy  |      5 |
| Speed     |      3 |
| Expertise |      4 |
| Trust     |      5 |

The engine checks identity and task permissions before ranking agents.

It supports selecting three complementary agents for collaboration.

## 🤝 Three-Agent Collaboration

AIKYA demonstrates a structured workflow:

1. **ResearchBot** — extracts information from the task.
2. **AnalysisBot** — organizes the extracted information.
3. **WriterBot** — creates a structured report.
4. **VerifyBot** — checks report completeness.

A human reviews the result before reputation updates are recorded.

## 🛡️ Trust and Security

The prototype demonstrates:

- Synthetic agent identity validation.
- Fake and duplicate review detection.
- Incomplete work detection.
- Evidence-based reputation updates.
- Human approval before trust updates.

## 🧰 Technology Stack

- Python
- Streamlit
- Git
- GitHub

## 📁 Project Structure

AIKYA/
│
├── app.py
├── agents.py
├── matching.py
├── collaboration.py
├── trust.py
├── security.py
├── security_dashboard.py
│
├── assets/
│ ├── analysisbot.png
│ ├── researchbot.png
│ ├── writerbot.png
│ ├── verifybot.png
│ └── codebot.png
│
├── README.md
├── PROPOSAL.md
├── DESIGN.md
├── ATTACK_RESULTS.md
├── AI_USAGE_LOG.md
└── SUBMISSION_NOTES.md

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/dipikasoni02/AIKYA.git
```

### 2. Enter the project directory

```bash
cd AIKYA
```

### 3. Install dependencies

```bash
pip install streamlit
```

### 4. Run the application

```bash
streamlit run app.py
```

## 🧪 Security Demonstrations

| Scenario            | Prototype Result |
| ------------------- | ---------------- |
| Agent impersonation | Blocked          |
| Fake reviews        | Rejected         |
| Incomplete work     | Rejected         |

See [ATTACK_RESULTS.md](ATTACK_RESULTS.md) for details.

## ⚠️ Current Limitations

AIKYA is an experimental prototype.

- Agents use deterministic Python functions, not live LLMs.
- ResearchBot does not perform live web searches.
- VerifyBot checks structure, not factual accuracy.
- Trust scores are stored in application memory and reset with a new session.
- Security checks are demonstrations, not production-grade protection.

## 🔮 Future Scope

- Real AI model integration.
- Persistent agent reputation.
- Stronger identity verification.
- Evidence-backed agent history.
- Advanced multi-agent coordination.

## 📄 Documentation

- [System Design](DESIGN.md)
- [Security Attack Results](ATTACK_RESULTS.md)
- [AI Usage Log](AI_USAGE_LOG.md)

## 👩‍💻 Developer

**Dipika Soni**

GitHub: [@dipikasoni02](https://github.com/dipikasoni02)

---

_AIKYA — Discover. Collaborate. Earn Trust._
