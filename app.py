
import streamlit as st

from agents import agents
from matching import calculate_match
from collaboration import (
    extract_information,
    analyse_information,
    create_report,
    verify_report
)
from trust import record_task_result


st.set_page_config(
    page_title="AIKYA",
    page_icon="🤝",
    layout="wide"
)

st.title("🤝 AIKYA")
st.subheader("The Agent Collaboration Network")
st.caption("Discover. Collaborate. Earn Trust.")

st.info(
    "Prototype notice: Agent profiles use demo metrics. "
    "Collaboration uses deterministic Python processing, "
    "not live AI models."
)

st.divider()

# TASK INPUT

st.header("Describe your task")

task = st.text_area(
    "What do you want to accomplish?",
    placeholder="Example: Analyse student feedback and prepare a summary."
)

# PRIORITIES

st.header("Set your priorities")

col1, col2 = st.columns(2)

with col1:
    accuracy = st.slider("Accuracy", 1, 5, 5)
    expertise = st.slider("Expertise", 1, 5, 4)

with col2:
    speed = st.slider("Speed", 1, 5, 3)
    trust = st.slider("Trust", 1, 5, 5)

priorities = {
    "accuracy": accuracy,
    "speed": speed,
    "expertise": expertise,
    "trust": trust
}

# DISCOVER REQUIRED AGENTS

if st.button("Find My Agents", type="primary"):

    if not task.strip():
        st.warning("Please describe your task.")

    else:
        required_roles = [
            ("research", "ResearchBot"),
            ("analysis", "AnalysisBot"),
            ("writing", "WriterBot")
        ]

        selected_team = []

        for capability, expected_name in required_roles:

            eligible = [
                agent for agent in agents
                if capability in agent["capabilities"]
            ]

            if eligible:
                selected = next(
                    (
                        agent for agent in eligible
                        if agent["name"] == expected_name
                    ),
                    eligible[0]
                )

                selected_team.append({
                    "agent": selected,
                    "score": calculate_match(selected, priorities)
                })

        if len(selected_team) == 3:
            st.session_state["task"] = task
            st.session_state["team"] = selected_team
            st.session_state["step_index"] = 0
            st.session_state["results"] = {}
            st.session_state["workflow_status"] = "ready"
            st.session_state["verified"] = False
            st.session_state["trust_records"] = []
            st.success("Three complementary agents discovered!")
        else:
            st.error("Unable to find all three required agents.")

# RECOMMENDED TEAM

if "team" in st.session_state:

    team = st.session_state["team"]

    st.divider()
    st.header("Recommended Agent Team")

    for item in team:
        agent = item["agent"]

        with st.container(border=True):
            st.subheader(agent["name"])
            st.write("Role:", agent["role"])
            st.write("Match score:", f'{item["score"]}/100')
            st.write("Capabilities:", ", ".join(agent["capabilities"]))
            st.write("Demo trust score:", f'{agent["trust"]}/100')

    # HUMAN OVERSIGHT

    st.divider()
    st.header("Human Oversight")

    status = st.session_state["workflow_status"]

    st.write("Workflow status:", status.upper())

    if status in ["ready", "running"]:

        step = st.session_state["step_index"]

        if step < 3:
            st.write(f"Next operation: {step + 1} of 3")

            if st.button("Run Next Agent", type="primary"):

                current_task = st.session_state["task"]
                results = st.session_state["results"]

                if step == 0:
                    results["research"] = extract_information(
                        current_task
                    )

                elif step == 1:
                    results["analysis"] = analyse_information(
                        results["research"]
                    )

                elif step == 2:
                    results["report"] = create_report(
                        results["analysis"]
                    )

                st.session_state["step_index"] += 1

                if st.session_state["step_index"] == 3:
                    st.session_state["workflow_status"] = "completed"
                else:
                    st.session_state["workflow_status"] = "running"

                st.rerun()

        if st.button("Stop Collaboration"):
            st.session_state["workflow_status"] = "stopped"
            st.rerun()

    elif status == "stopped":
        st.warning("Collaboration stopped by human oversight.")

    elif status == "completed":
        st.success("All three agents completed their operations.")

    # AGENT ACTIVITY

    st.divider()
    st.header("Agent Activity Log")

    results = st.session_state["results"]

    if "research" in results:
        with st.expander("Step 1: ResearchBot", expanded=True):
            st.write(results["research"])

    if "analysis" in results:
        with st.expander("Step 2: AnalysisBot", expanded=True):
            st.write(results["analysis"])

    if "report" in results:
        with st.expander("Step 3: WriterBot", expanded=True):
            st.text(results["report"]["final_report"])

    # VERIFICATION

    if status == "completed":

        st.divider()
        st.header("Quality Verification")

        if "verification" not in results:
            results["verification"] = verify_report(
                results["report"]
            )

        verification = results["verification"]

        for check, passed in verification["checks"].items():
            st.write(
                ("✅ " if passed else "❌ ") + check
            )

        st.write(
            "Verification result:",
            "PASSED" if verification["passed"] else "FAILED"
        )

        # HUMAN APPROVAL

        if not st.session_state["verified"]:

            approved = st.checkbox(
                "I reviewed the report and approve this result."
            )

            if st.button("Submit Human Verification"):

                if approved and verification["passed"]:

                    for item in team:
                        record = record_task_result(
                            item["agent"],
                            st.session_state["task"],
                            "verified_success",
                            "Human-reviewed prototype report."
                        )

                        st.session_state["trust_records"].append(record)

                    st.session_state["verified"] = True
                    st.success("Human verification recorded!")
                    st.rerun()

                else:
                    st.warning(
                        "Review the report and confirm all checks pass."
                    )

        else:
            st.success("Human verification completed.")

    # TRUST RECORDS

    if st.session_state["trust_records"]:

        st.divider()
        st.header("Trust & Reputation Records")

        for record in st.session_state["trust_records"]:

            with st.container(border=True):
                st.write("Agent:", record["agent"])
                st.write("Result:", record["result"])
                st.write("Evidence:", record["evidence"])
                st.write("Previous trust:", record["previous_trust"])
                st.write("Updated trust:", record["updated_trust"])
                st.write("Change:", record["change"])
