
import streamlit as st
import copy
from datetime import datetime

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


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AIKYA | Agent Collaboration Network",
    page_icon="🤝",
    layout="wide"
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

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


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🤝 AIKYA")
st.subheader("The Agent Collaboration Network")

st.markdown(
    "**Discover. Collaborate. Earn Trust.**"
)

st.caption(
    "A prototype network where AI agents are matched, "
    "collaborate, and build evidence-based trust under human oversight."
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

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


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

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


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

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

    st.subheader("Signature Innovation")

    st.markdown(
        """
        ### PriorityMatch Engine

        AIKYA does not simply select the highest-rated agent.

        It evaluates four user-defined priorities:

        - Accuracy
        - Speed
        - Expertise
        - Trust

        It then ranks eligible agents and supports the selection
        of a complementary collaboration team.
        """
    )

    st.info(
        "Human oversight remains part of the workflow. "
        "The user can inspect results before approving reputation updates."
    )


# --------------------------------------------------
# PRIORITYMATCH ENGINE
# --------------------------------------------------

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


# --------------------------------------------------
# AGENT NETWORK
# --------------------------------------------------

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

            col1, col2 = st.columns(2)

            with col1:
                st.write("Agent ID:", agent["id"])
                st.write("Owner ID:", agent["owner_id"])
                st.write("Identity Status:", agent["identity_status"])

            with col2:
                st.write(
                    "Identity Check:",
                    "Passed" if identity_ok else "Failed"
                )

                st.write(
                    "Task Permission:",
                    "Granted" if permission_ok else "Denied"
                )

            st.write("Capabilities:")
            st.write(", ".join(agent["capabilities"]))

            st.write("Permissions:")
            st.write(", ".join(agent["permissions"]))

            st.write("Trust Score:", agent["trust"])


# --------------------------------------------------
# COLLABORATION WORKSPACE
# --------------------------------------------------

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

        for item in st.session_state.team:

            agent = item["agent"]

            st.write(
                f"**{agent['name']}** — "
                f"{agent['role']} | "
                f"Match: {item['score']:.2f}/100"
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

                # STEP 1: RESEARCH

                with st.spinner("ResearchBot is processing..."):

                    research = extract_information(task_text)

                st.session_state.results["research"] = research

                # STEP 2: ANALYSIS

                with st.spinner("AnalysisBot is processing..."):

                    analysis = analyse_information(research)

                st.session_state.results["analysis"] = analysis

                # STEP 3: REPORT

                with st.spinner("WriterBot is preparing the report..."):

                    report = create_report(analysis)

                st.session_state.results["report"] = report

                # STEP 4: VERIFICATION

                verification = verify_report(report)

                st.session_state.results["verification"] = verification

                st.session_state.workflow_status = "completed"
                st.session_state.verified = False

                st.success("Collaboration workflow completed.")

            except Exception as error:

                st.session_state.workflow_status = "error"

                st.error(
                    f"Workflow failed: {error}"
                )

        # DISPLAY RESULTS

        results = st.session_state.results

        if "research" in results:

            st.divider()
            st.subheader("Step 1: ResearchBot")

            st.write(
                results["research"]["findings"]
            )

        if "analysis" in results:

            st.subheader("Step 2: AnalysisBot")

            st.write(
                results["analysis"]["key_points"]
            )

        if "report" in results:

            st.subheader("Step 3: WriterBot")

            st.code(
                results["report"]["final_report"],
                language="text"
            )

        # VERIFICATION

        if st.session_state.workflow_status == "completed":

            st.divider()

            st.header("Step 4: Quality Verification")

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
                "This verifier checks report structure, not independent factual accuracy."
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

                            st.session_state.trust_records.append(
                                record
                            )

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


# --------------------------------------------------
# TRUST AND REPUTATION
# --------------------------------------------------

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


# --------------------------------------------------
# SECURITY DASHBOARD
# --------------------------------------------------

elif page == "Security & Attack Simulation":

    render_security_dashboard()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "AIKYA — Discover. Collaborate. Earn Trust. | "
    "Prototype demonstration using synthetic data."
)
