def calculate_reputation(current_score, task_result):
    """
    Update reputation using recorded task evidence.
    """

    changes = {
    "verified_success": 5,
    "partial_success": 2,
    "failed": -3,
    "security_violation": -10,
    "pending_review": 0
}

    change = changes.get(task_result, 0)

    new_score = current_score + change

    return max(0, min(100, new_score))


def record_task_result(agent, task_name, result, evidence):
    """
    Record an agent's task outcome and update its reputation.
    """

    old_score = agent["trust"]

    new_score = calculate_reputation(
        old_score,
        result
    )

    record = {
        "agent": agent["name"],
        "task": task_name,
        "result": result,
        "evidence": evidence,
        "previous_trust": old_score,
        "updated_trust": new_score,
        "change": new_score - old_score
    }

    agent["trust"] = new_score

    return record