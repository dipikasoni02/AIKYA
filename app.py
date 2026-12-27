
import streamlit as st

from matching import (
    find_matching_agents,
    select_complementary_team
)
from collaboration import run_collaboration

st.set_page_config(
    page_title="AIKYA",
    page_icon="🤝",
    layout="wide"
)

st.title("🤝 AIKYA")
st.subheader("The Agent Collaboration Network")
st.caption("Discover. Collaborate. Earn Trust.")

st.divider()

st.header("Describe your task")

task = st.text_area(
    "What do you want to accomplish?",
    placeholder="Example: Research renewable energy trends and prepare a report."
)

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

if st.button("Find My Agents", type="primary"):

    if not task.strip():
        st.warning("Please describe your task.")

    else:
        ranked = find_matching_agents(priorities)
        team = select_complementary_team(ranked, 3)

        st.session_state["task"] = task
        st.session_state["team"] = team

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
            st.write("Trust score:", f'{agent["trust"]}/100')

    if len(team) == 3:

        st.divider()
        st.header("Agent Collaboration")

        if st.button("Start Collaboration", type="primary"):

            result = run_collaboration(
                st.session_state["task"],
                team
            )

            st.session_state["collaboration_result"] = result

    if "collaboration_result" in st.session_state:

        result = st.session_state["collaboration_result"]

        st.success("Collaboration workflow completed!")

        st.subheader("Activity Log")

        for activity in result["activity_log"]:

            with st.expander(
                f'Step {activity["step"]}: {activity["agent"]}'
            ):
                st.write("Role:", activity["role"])
                st.write("Status:", activity["status"])
                st.write("Contribution:")
                st.write(activity["contribution"])

        st.subheader("Final Contributions")

        for contribution in result["final_contributions"]:
            st.write(
                f'**{contribution["agent"]}:** '
                f'{contribution["contribution"]}'
            )
