
import streamlit as st

from matching import (
    find_matching_agents,
    select_complementary_team
)
from collaboration import run_collaboration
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
    "Prototype notice: Agent profiles and collaboration "
    "are simulated. Trust changes are recorded from "
    "human-reviewed prototype outcomes."
)

st.divider()

# TASK INPUT

st.header("Describe your task")

task = st.text_area(
    "What do you want to accomplish?",
    placeholder="Example: Analyse a dataset and prepare a report."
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

# AGENT DISCOVERY

if st.button("Find My Agents", type="primary"):

    if not task.strip():
        st.warning("Please describe your task.")

    else:
        ranked = find_matching_agents(priorities)
        team = select_complementary_team(ranked, 3)

        st.session_state["task"] = task
        st.session_state["team"] = team

        st.session_state.pop("collaboration_result", None)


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
            st.write(
                "Capabilities:",
                ", ".join(agent["capabilities"])
            )
            st.write("Initial trust score:", f'{agent["trust"]}/100')

    # COLLABORATION

    st.divider()
    st.header("Agent Collaboration")

    if st.button("Start Collaboration", type="primary"):

        result = run_collaboration(
            st.session_state["task"],
            team
        )

        st.session_state["collaboration_result"] = result

    # COLLABORATION RESULTS

    if "collaboration_result" in st.session_state:

        result = st.session_state["collaboration_result"]

        st.success("Prototype collaboration workflow completed!")

        st.subheader("Activity Log")

        for activity in result["activity_log"]:

            with st.expander(
                f'Step {activity["step"]}: {activity["agent"]}'
            ):

                st.write("Role:", activity["role"])
                st.write("Status:", activity["status"])
                st.write("Contribution:")
                st.write(activity["contribution"])

        # FINAL CONTRIBUTIONS

        st.subheader("Final Contributions")

        for contribution in result["final_contributions"]:

            st.write(
                f'**{contribution["agent"]}:** '
                f'{contribution["contribution"]}'
            )

        # HUMAN VERIFICATION

        st.divider()
        st.subheader("Human Verification")

        if result.get("verified", False):

            st.success(
                "This prototype task has already been approved."
            )

        else:

            st.info(
                "Review the contributions before approving "
                "their reputation updates."
            )

            approved = st.checkbox(
                "I have reviewed the contributions and "
                "approve this prototype task as successful.",
                key="human_approval"
            )

            if st.button("Submit Verification"):

                if approved:

                    for record in result["trust_records"]:

                        agent_record = next(
                            item["agent"]
                            for item in team
                            if item["agent"]["name"] == record["agent"]
                        )

                        updated_record = record_task_result(
                            agent_record,
                            record["task"],
                            "verified_success",
                            "Human-approved prototype contribution."
                        )

                        record.update(updated_record)

                    result["verified"] = True

                    st.session_state["collaboration_result"] = result

                    st.success("Human verification recorded!")

                    st.rerun()

                else:

                    st.warning(
                        "Please review the contributions before approving."
                    )

        # TRUST RECORDS

        st.divider()
        st.subheader("Trust & Reputation Records")

        for record in result["trust_records"]:

            with st.container(border=True):

                st.write("Agent:", record["agent"])
                st.write("Task:", record["task"])
                st.write("Result:", record["result"])
                st.write("Evidence:", record["evidence"])

                st.write(
                    "Previous trust:",
                    record["previous_trust"]
                )

                st.write(
                    "Updated trust:",
                    record["updated_trust"]
                )

                st.write(
                    "Reputation change:",
                    record["change"]
                )
