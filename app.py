import streamlit as st
import copy
from pathlib import Path

from agents import agents, verify_agent_identity, check_agent_permission
from matching import calculate_match
from collaboration import (
    extract_information,
    analyse_information,
    create_report,
    verify_report
)
from trust import record_task_result
from security_dashboard import render_security_dashboard


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AIKYA | Agent Collaboration Network",
    page_icon="🤝",
    layout="wide"
)


# ==================================================
# AGENT IMAGES
# ==================================================

ASSET_DIR = Path(__file__).parent / "assets"

AGENT_IMAGES = {
    "ResearchBot": ASSET_DIR / "researchbot.png",
    "AnalysisBot": ASSET_DIR / "analysisbot.png",
    "WriterBot": ASSET_DIR / "writerbot.png",
    "VerifyBot": ASSET_DIR / "verifybot.png",
    "CodeBot": ASSET_DIR / "codebot.png"
}


def show_agent_mascot(agent_name, width=150):

    image_path = AGENT_IMAGES.get(agent_name)

    if image_path and image_path.is_file():
        st.image(str(image_path), width=width)
    else:
        st.warning(f"{agent_name} image unavailable")


# ==================================================
# AIKYA VISUAL THEME
# ==================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --aikya-bg: #090f1f;
    --aikya-panel: #121d32;
    --aikya-border: #293b5c;
    --aikya-purple: #8b5cf6;
    --aikya-cyan: #22d3ee;
    --aikya-text: #edf3ff;
    --aikya-muted: #9aacc8;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    color: var(--aikya-text);
    background:
        radial-gradient(ellipse at 12% 0%, rgba(93, 55, 180, .22), transparent 34%),
        radial-gradient(ellipse at 92% 8%, rgba(14, 165, 233, .14), transparent 30%),
        linear-gradient(145deg, #090f1f 0%, #0c1427 52%, #0a1222 100%);
}

[data-testid="stHeader"] {
    background: rgba(9, 15, 31, .72);
}

[data-testid="stAppViewContainer"] > .main .block-container {
    max-width: 1440px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    color: #f4f7ff !important;
    font-weight: 750 !important;
    letter-spacing: -.035em;
}

p, label, [data-testid="stCaptionContainer"] {
    color: var(--aikya-muted);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111a2e 0%, #0b1222 100%);
    border-right: 1px solid var(--aikya-border);
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(25,39,65,.96), rgba(16,27,47,.96));
    border: 1px solid var(--aikya-border);
    border-radius: 16px;
    padding: 18px 20px;
    box-shadow: 0 10px 28px rgba(0,0,0,.16);
}

[data-testid="stMetricLabel"] {
    color: #a9bad5 !important;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: var(--aikya-cyan) !important;
    font-weight: 800;
}

.stButton > button {
    color: #fff !important;
    background: linear-gradient(105deg, #7547e8 0%, #4269e8 58%, #168dbb 100%);
    border: 1px solid rgba(167,139,250,.55);
    border-radius: 11px;
    min-height: 2.65rem;
    font-weight: 700;
    transition: all .18s ease;
}

.stButton > button:hover {
    color: #fff !important;
    border-color: var(--aikya-cyan);
    transform: translateY(-1px);
}

.stTextInput input,
.stTextArea textarea,
[data-baseweb="select"] > div {
    color: var(--aikya-text) !important;
    background: #101a2d !important;
    border: 1px solid #344867 !important;
    border-radius: 10px !important;
}

[data-testid="stExpander"] {
    background: rgba(18,29,50,.86);
    border: 1px solid var(--aikya-border);
    border-radius: 13px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, rgba(20,32,54,.92), rgba(15,25,44,.92));
    border: 1px solid var(--aikya-border);
    border-radius: 15px;
}

[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, var(--aikya-purple), var(--aikya-cyan));
}

hr {
    border-color: #293b5c !important;
}

code {
    color: #9eeaf4 !important;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SESSION STATE
# ==================================================

if "agent_data" not in st.session_state:
    st.session_state.agent_data = copy.deepcopy(agents)

if "results" not in st.session_state:
    st.session_state.results = {}

if "team" not in st.session_state:
    st.session_state.team = []

if "trust_records" not in st.session_state:
    st.session_state.trust_records = []

if "workflow_status" not in st.session_state:
    st.session_state.workflow_status = "ready"

if "verified" not in st.session_state:
    st.session_state.verified = False

if "task" not in st.session_state:
    st.session_state.task = ""

if "priorities" not in st.session_state:
    st.session_state.priorities = {
        "accuracy": 5,
        "speed": 3,
        "expertise": 4,
        "trust": 5
    }


# ==================================================
# HEADER
# ==================================================

st.title("🤝 AIKYA")
st.subheader("The Agent Collaboration Network")

st.markdown("**Discover. Collaborate. Earn Trust.**")

st.caption(
    "A prototype network where AI agents are matched, "
    "collaborate, and build evidence-based trust under human oversight."
)

st.divider()


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("AIKYA Navigation")

page = st.sidebar.radio(
    "Choose a section",
    [
        "Dashboard",
        "PriorityMatch Engine",
        "Agent Network",
        "Collaboration Workspace",
        "Trust & Reputation",
        "Security & Attack Simulation"
    ]
)

st.sidebar.divider()

st.sidebar.caption("AIKYA Prototype | 2026")

st.sidebar.info(
    "This prototype uses deterministic Python agents "
    "and synthetic demo data. It does not connect to live AI models."
)


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def get_agent(name):

    for agent in st.session_state.agent_data:

        if agent["name"] == name:
            return agent

    return None


def get_eligible_agents():

    eligible = []

    for agent in st.session_state.agent_data:

        identity_ok = verify_agent_identity(agent)

        permission_ok = check_agent_permission(
            agent,
            "read_task"
        )

        if identity_ok and permission_ok:
            eligible.append(agent)

    return eligible


def calculate_current_scores():

    scores = []

    for agent in get_eligible_agents():

        score = calculate_match(
            agent,
            st.session_state.priorities
        )

        scores.append({
            "agent": agent,
            "score": score
        })

    return sorted(
        scores,
        key=lambda item: item["score"],
        reverse=True
    )


def reset_workflow():

    st.session_state.results = {}
    st.session_state.team = []
    st.session_state.workflow_status = "ready"
    st.session_state.verified = False
    st.session_state.trust_records = []


# ==================================================
# DASHBOARD
# ==================================================

if page == "Dashboard":

    st.header("AIKYA Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Registered Demo Agents",
            len(st.session_state.agent_data)
        )

    with col2:
        st.metric(
            "Eligible Agents",
            len(get_eligible_agents())
        )

    with col3:
        st.metric(
            "Trust Records",
            len(st.session_state.trust_records)
        )

    st.divider()

    st.subheader("Meet Your AIKYA Agents")

    mascot_data = [
        (
            "ResearchBot",
            "Research Specialist",
            "Collects and extracts relevant task information."
        ),
        (
            "AnalysisBot",
            "Data Analyst",
            "Organises information and prepares key insights."
        ),
        (
            "WriterBot",
            "Report Writer",
            "Transforms analysis into structured reports."
        ),
        (
            "VerifyBot",
            "Quality Verifier",
            "Checks report structure and required sections."
        ),
        (
            "CodeBot",
            "Coding Agent Concept",
            "Reserved for future code-focused collaboration."
        )
    ]

    for start in range(0, len(mascot_data), 3):

        columns = st.columns(3)

        for column, item in zip(
            columns,
            mascot_data[start:start + 3]
        ):

            name, role, description = item

            with column:

                with st.container(border=True):

                    show_agent_mascot(name, 160)

                    st.markdown(f"### {name}")
                    st.caption(role)
                    st.write(description)

    st.divider()

    st.subheader("How AIKYA Works")

    steps = [
        ("01", "Discover", "Find suitable agents automatically."),
        ("02", "Match", "Rank agents using user priorities."),
        ("03", "Collaborate", "Coordinate three complementary agents."),
        ("04", "Verify", "Check the generated output."),
        ("05", "Build Trust", "Record evidence-based outcomes.")
    ]

    columns = st.columns(5)

    for column, item in zip(columns, steps):

        with column:
            st.markdown(f"### {item[0]}")
            st.markdown(f"**{item[1]}**")
            st.caption(item[2])

    st.divider()

    st.subheader("🚀 Signature Innovation")

    st.markdown("""
    ### PriorityMatch Engine

    AIKYA does not simply select the highest-rated agent.

    It evaluates four user-defined priorities:

    - Accuracy
    - Speed
    - Expertise
    - Trust

    It then ranks eligible agents and supports the selection
    of a complementary collaboration team.
    """)

    st.info(
        "Human oversight remains part of the workflow. "
        "The user can inspect results before approving reputation updates."
    )


# ==================================================
# PRIORITYMATCH ENGINE
# ==================================================

elif page == "PriorityMatch Engine":

    st.header("🎯 PriorityMatch Engine")

    st.write(
        "Set the importance of each factor. "
        "AIKYA calculates explainable match scores."
    )

    st.caption(
        "Each priority is a weight from 1 to 5. "
        "The weights are normalized during scoring."
    )

    col1, col2 = st.columns(2)

    with col1:

        accuracy = st.slider(
            "Accuracy Priority",
            1, 5,
            st.session_state.priorities["accuracy"]
        )

        speed = st.slider(
            "Speed Priority",
            1, 5,
            st.session_state.priorities["speed"]
        )

    with col2:

        expertise = st.slider(
            "Expertise Priority",
            1, 5,
            st.session_state.priorities["expertise"]
        )

        trust = st.slider(
            "Trust Priority",
            1, 5,
            st.session_state.priorities["trust"]
        )

    st.session_state.priorities = {
        "accuracy": accuracy,
        "speed": speed,
        "expertise": expertise,
        "trust": trust
    }

    st.divider()

    st.subheader("Matching Formula")

    st.latex(
        r"M = \frac{A W_A + S W_S + E W_E + T W_T}"
        r"{W_A + W_S + W_E + W_T}"
    )

    st.caption(
        "A, S, E and T are agent scores. "
        "W represents the corresponding user priority."
    )

    ranked = calculate_current_scores()

    st.subheader("Agent Match Results")

    if ranked:

        for index, item in enumerate(ranked, start=1):

            agent = item["agent"]

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:

                    st.markdown(
                        f"**{index}. {agent['name']}**"
                    )

                    st.caption(agent["role"])

                with col2:

                    st.metric(
                        "Match Score",
                        f"{item['score']:.2f}/100"
                    )

                st.progress(
                    max(0.0, min(1.0, item["score"] / 100))
                )

                st.caption(
                    f"Accuracy: {agent['accuracy']} | "
                    f"Speed: {agent['speed']} | "
                    f"Expertise: {agent['expertise']} | "
                    f"Trust: {agent['trust']}"
                )

                st.caption(
                    "Eligibility: Identity and read-task permission checked."
                )

    else:

        st.warning("No eligible agents found.")


# ==================================================
# AGENT NETWORK
# ==================================================

elif page == "Agent Network":

    st.header("🌐 Agent Network")

    st.write(
        "Explore the synthetic agent profiles registered in AIKYA."
    )

    for agent in st.session_state.agent_data:

        identity_ok = verify_agent_identity(agent)

        permission_ok = check_agent_permission(
            agent,
            "read_task"
        )

        with st.expander(
            f"{agent['name']} — {agent['role']}"
        ):

            col1, col2 = st.columns([1, 2])

            with col1:
                show_agent_mascot(agent["name"], 180)

            with col2:

                st.write("Agent ID:", agent["id"])
                st.write("Owner ID:", agent["owner_id"])
                st.write("Identity Status:", agent["identity_status"])

                st.write(
                    "Identity Check:",
                    "Passed" if identity_ok else "Failed"
                )

                st.write(
                    "Task Permission:",
                    "Granted" if permission_ok else "Denied"
                )

                st.write("Trust Score:", agent["trust"])

            st.write("Capabilities:")
            st.write(", ".join(agent["capabilities"]))

            st.write("Permissions:")
            st.write(", ".join(agent["permissions"]))


# ==================================================
# COLLABORATION WORKSPACE
# ==================================================

elif page == "Collaboration Workspace":

    st.header("🤝 Collaboration Workspace")

    st.write(
        "Submit a task and let AIKYA select a suitable team "
        "and coordinate its work."
    )

    task = st.text_area(
        "Enter your task",
        value=st.session_state.task,
        placeholder=(
            "Example: Explain the importance of renewable energy "
            "and prepare a structured summary."
        ),
        height=120
    )

    if st.button(
        "Discover & Match Agents",
        type="primary",
        use_container_width=True
    ):

        if not task.strip():

            st.warning("Please enter a task first.")

        else:

            st.session_state.task = task.strip()
            st.session_state.results = {}
            st.session_state.trust_records = []
            st.session_state.verified = False

            ranked = calculate_current_scores()

            required_team_names = [
                "ResearchBot",
                "AnalysisBot",
                "WriterBot"
            ]

            selected = []

            for name in required_team_names:

                matching_item = next(
                    (
                        item for item in ranked
                        if item["agent"]["name"] == name
                    ),
                    None
                )

                if matching_item:
                    selected.append(matching_item)

            if len(selected) == 3:

                st.session_state.team = selected
                st.session_state.workflow_status = "matched"

                st.success("Three eligible agents selected.")

            else:

                st.session_state.team = []

                st.warning(
                    "The required three-agent team could not be formed. "
                    "Check agent identities and permissions."
                )

    if st.session_state.team:

        st.divider()

        st.subheader("Selected Collaboration Team")

        col1, col2, col3 = st.columns(3)

        team_columns = [col1, col2, col3]

        for column, item in zip(
            team_columns,
            st.session_state.team
        ):

            agent = item["agent"]

            with column:

                with st.container(border=True):

                    show_agent_mascot(agent["name"], 130)

                    st.markdown(f"**{agent['name']}**")
                    st.caption(agent["role"])

                    st.metric(
                        "Match Score",
                        f"{item['score']:.2f}/100"
                    )

        st.divider()

        st.subheader("Execute Collaboration")

        if st.button(
            "Run Three-Agent Workflow",
            type="primary",
            use_container_width=True
        ):

            task_text = st.session_state.task

            try:

                with st.spinner("ResearchBot is processing..."):

                    research = extract_information(task_text)

                st.session_state.results["research"] = research

                with st.spinner("AnalysisBot is processing..."):

                    analysis = analyse_information(research)

                st.session_state.results["analysis"] = analysis

                with st.spinner("WriterBot is preparing the report..."):

                    report = create_report(analysis)

                st.session_state.results["report"] = report

                with st.spinner("VerifyBot is checking report structure..."):

                    verification = verify_report(report)

                st.session_state.results["verification"] = verification

                st.session_state.workflow_status = "completed"
                st.session_state.verified = False

                st.success("Collaboration workflow completed.")

            except Exception as error:

                st.session_state.workflow_status = "error"

                st.error(f"Workflow failed: {error}")

        # DISPLAY RESEARCH

        results = st.session_state.results

        if "research" in results:

            st.divider()

            col1, col2 = st.columns([1, 4])

            with col1:
                show_agent_mascot("ResearchBot", 130)

            with col2:

                st.subheader("Step 1: ResearchBot")
                st.write(results["research"]["findings"])

        # DISPLAY ANALYSIS

        if "analysis" in results:

            col1, col2 = st.columns([1, 4])

            with col1:
                show_agent_mascot("AnalysisBot", 130)

            with col2:

                st.subheader("Step 2: AnalysisBot")
                st.write(results["analysis"]["key_points"])

        # DISPLAY REPORT

        if "report" in results:

            col1, col2 = st.columns([1, 4])

            with col1:
                show_agent_mascot("WriterBot", 130)

            with col2:

                st.subheader("Step 3: WriterBot")

                st.code(
                    results["report"]["final_report"],
                    language="text"
                )

        # VERIFICATION

        if st.session_state.workflow_status == "completed":

            st.divider()

            st.header("Step 4: Quality Verification")

            col1, col2 = st.columns([1, 4])

            with col1:
                show_agent_mascot("VerifyBot", 140)

            with col2:

                st.write(
                    "VerifyBot checks the structure of the generated report."
                )

                st.caption(
                    "It checks required report structure, "
                    "not independent factual accuracy."
                )

            verification = results["verification"]

            for check, passed in verification["checks"].items():

                st.write(
                    ("✅ " if passed else "❌ ") + check
                )

            if verification["passed"]:

                st.success("Structural verification passed.")

            else:

                st.error("Structural verification failed.")

            st.caption(
                "This verifier checks report structure, "
                "not independent factual accuracy."
            )

            if not st.session_state.verified:

                approved = st.checkbox(
                    "I reviewed the report and approve the recorded outcomes."
                )

                if st.button(
                    "Submit Human Verification",
                    type="primary"
                ):

                    if approved and verification["passed"]:

                        findings = results["research"].get(
                            "findings", []
                        )

                        key_points = results["analysis"].get(
                            "key_points", []
                        )

                        report_text = results["report"].get(
                            "final_report", ""
                        )

                        evidence_by_agent = {

                            "ResearchBot": (
                                "partial_success",
                                f"Extracted {len(findings)} task statements. "
                                "Output presence checked; facts not independently verified."
                            ),

                            "AnalysisBot": (
                                "partial_success",
                                f"Prepared {len(key_points)} analysis points. "
                                "Output structure checked; reasoning not independently verified."
                            ),

                            "WriterBot": (
                                "verified_success",
                                f"Generated a report of {len(report_text)} characters. "
                                "Structural checks passed and human approval was recorded."
                            )
                        }

                        for item in st.session_state.team:

                            agent = item["agent"]

                            result, evidence = evidence_by_agent.get(
                                agent["name"],
                                (
                                    "pending_review",
                                    "No attributable contribution evidence."
                                )
                            )

                            record = record_task_result(
                                agent,
                                st.session_state.task,
                                result,
                                evidence
                            )

                            st.session_state.trust_records.append(record)

                        st.session_state.verified = True

                        st.success(
                            "Human verification and trust records saved."
                        )

                        st.rerun()

                    else:

                        st.warning(
                            "Review the report, approve it, "
                            "and ensure verification passes."
                        )

            else:

                st.success("Human verification completed.")

                st.subheader("Individual Reputation Updates")

                for record in st.session_state.trust_records:

                    st.write(
                        f"**{record['agent']}**: "
                        f"{record['previous_trust']} → "
                        f"{record['updated_trust']} "
                        f"({record['change']:+})"
                    )

                    st.caption(record["evidence"])

        st.divider()

        if st.button("Reset Current Workflow"):

            reset_workflow()
            st.session_state.task = ""
            st.rerun()


# ==================================================
# TRUST AND REPUTATION
# ==================================================

elif page == "Trust & Reputation":

    st.header("🏅 Trust & Reputation")

    st.write(
        "AIKYA records reputation changes based on task outcomes "
        "and supporting evidence."
    )

    st.caption(
        "Trust scores in this prototype are in-memory demo values "
        "and reset when the application session is restarted."
    )

    for agent in st.session_state.agent_data:

        with st.container(border=True):

            col1, col2 = st.columns([1, 3])

            with col1:
                show_agent_mascot(agent["name"], 130)

            with col2:

                st.subheader(agent["name"])

                st.metric(
                    "Current Trust Score",
                    f"{agent['trust']}/100"
                )

                st.progress(
                    max(0.0, min(1.0, agent["trust"] / 100))
                )

    st.divider()

    st.subheader("Reputation History")

    if st.session_state.trust_records:

        for record in reversed(st.session_state.trust_records):

            with st.expander(
                f"{record['agent']} — {record['result']}"
            ):

                st.write("Task:", record["task"])
                st.write("Evidence:", record["evidence"])

                st.write(
                    "Previous Score:",
                    record["previous_trust"]
                )

                st.write(
                    "Updated Score:",
                    record["updated_trust"]
                )

                st.write(
                    "Change:",
                    f"{record['change']:+}"
                )

    else:

        st.info(
            "No reputation updates yet. "
            "Complete a collaboration and submit human verification."
        )


# ==================================================
# SECURITY DASHBOARD
# ==================================================

elif page == "Security & Attack Simulation":

    render_security_dashboard()


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "AIKYA — Discover. Collaborate. Earn Trust. | "
    "Prototype demonstration using synthetic data."
)