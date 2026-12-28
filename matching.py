
from agents import (
    agents,
    verify_agent_identity,
    check_agent_permission
)


def calculate_match(agent, priorities):
    total_weight = sum(priorities.values())

    if total_weight == 0:
        return 0

    score = (
        agent["accuracy"] * priorities["accuracy"]
        + agent["speed"] * priorities["speed"]
        + agent["expertise"] * priorities["expertise"]
        + agent["trust"] * priorities["trust"]
    ) / total_weight

    return round(score, 2)


def check_eligibility(agent, required_capabilities=None):

    if required_capabilities is None:
        required_capabilities = []

    # Identity check
    if not verify_agent_identity(agent):
        return False

    # Permission check
    if not check_agent_permission(agent, "read_task"):
        return False

    # Capability check
    has_capabilities = all(
        capability in agent["capabilities"]
        for capability in required_capabilities
    )

    return has_capabilities


def find_matching_agents(priorities, required_capabilities=None):

    if required_capabilities is None:
        required_capabilities = []

    eligible_agents = []

    for agent in agents:

        if check_eligibility(agent, required_capabilities):

            score = calculate_match(agent, priorities)

            eligible_agents.append({
                "agent": agent,
                "score": score
            })

    return sorted(
        eligible_agents,
        key=lambda item: item["score"],
        reverse=True
    )


def select_complementary_team(ranked_agents, team_size=3):

    selected = []
    covered_capabilities = set()

    for item in ranked_agents:

        agent = item["agent"]
        capabilities = set(agent["capabilities"])

        if not selected or capabilities - covered_capabilities:

            selected.append(item)
            covered_capabilities.update(capabilities)

        if len(selected) == team_size:
            break

    return selected

 