 
from trust import record_task_result


def run_collaboration(task, team):

    activity_log = []
    shared_context = {
        "original_task": task,
        "previous_contributions": []
    }

    for index, item in enumerate(team):

        agent = item["agent"]
        name = agent["name"]
        role = agent["role"]
        capabilities = agent["capabilities"]

        if "research" in capabilities:
            contribution = (
                f"Task breakdown: Identify the main topic, "
                f"information needed and research questions for: {task}"
            )

        elif "analysis" in capabilities:
            previous = shared_context["previous_contributions"]

            contribution = (
                f"Analysis by {name}: Examine the task and "
                f"previous contribution. Identify key findings, "
                f"gaps and possible issues.\n"
                f"Previous work: {previous}"
            )

        elif "writing" in capabilities:
            previous = shared_context["previous_contributions"]

            contribution = (
                f"Draft prepared by {name}:\n"
                f"Task: {task}\n"
                f"Combined input: {previous}\n"
                f"Output: A structured response based on the "
                f"available contributions."
            )

        elif "verification" in capabilities:
            previous = shared_context["previous_contributions"]

            contribution = (
                f"Verification by {name}: Review the previous "
                f"contributions for completeness, consistency "
                f"and missing information.\n"
                f"Reviewed work: {previous}"
            )

        elif "coding" in capabilities:
            previous = shared_context["previous_contributions"]

            contribution = (
                f"Coding plan by {name}: Identify the technical "
                f"requirements and implementation steps for: {task}\n"
                f"Previous work: {previous}"
            )

        else:
            contribution = (
                f"{name} contributed using its capabilities: "
                f"{', '.join(capabilities)}"
            )

        shared_context["previous_contributions"].append({
            "agent": name,
            "role": role,
            "contribution": contribution
        })

        activity_log.append({
            "step": index + 1,
            "agent": name,
            "role": role,
            "status": "completed",
            "contribution": contribution
        })

    trust_records = []

    for item in team:
        agent = item["agent"]

        record = record_task_result(
            agent,
            task,
            "pending_review",
            "Contribution recorded; awaiting independent verification."
        )

        trust_records.append(record)

    return {
        "task": task,
        "activity_log": activity_log,
        "final_contributions": shared_context["previous_contributions"],
        "trust_records": trust_records,
        "status": "completed"
    }
