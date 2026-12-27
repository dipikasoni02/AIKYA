
from agents import agents


def calculate_match(agent, priorities):
    """
    Calculate an agent's match score using user priorities.
    """

    total_weight = sum(priorities.values())

    score = (
        agent["accuracy"] * priorities["accuracy"]
        + agent["speed"] * priorities["speed"]
        + agent["expertise"] * priorities["expertise"]
        + agent["trust"] * priorities["trust"]
    ) / total_weight

    return round(score, 2)


def check_eligibility(agent, required_capabilities):
    """
    Reject agents that lack required capabilities or permissions.
    """

    has_capabilities = all(
        capability in agent["capabilities"]
        for capability in required_capabilities
    )

    has_permission = "read_task" in agent["permissions"]

    return has_capabilities and has_permission


def find_matching_agents(priorities, required_capabilities=None):
    """
    Filter eligible agents and rank them by match score.
    """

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
    """
    Select agents with complementary capabilities.
    Avoid selecting agents that add no new capabilities.
    """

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
