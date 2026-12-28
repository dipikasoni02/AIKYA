
def calculate_reputation(current_score, task_result):
    """Calculate reputation changes from recorded task outcomes."""

    changes = {
        "verified_success": 5,
        "partial_success": 2,
        "failed": -3,
        "security_violation": -10,
        "pending_review": 0
    }

    change = changes.get(task_result, 0)

    return max(0, min(100, current_score + change))


def record_task_result(agent, task_name, result, evidence):
    """
    Record an individual agent's outcome.
    Missing evidence means the result stays pending review.
    """

    old_score = agent["trust"]

    if not isinstance(evidence, str) or not evidence.strip():
        result = "pending_review"
        evidence = "No supporting evidence provided."

    if result not in {
        "verified_success",
        "partial_success",
        "failed",
        "security_violation",
        "pending_review"
    }:
        result = "pending_review"

    new_score = calculate_reputation(old_score, result)

    record = {
        "agent": agent["name"],
        "agent_id": agent["id"],
        "task": task_name,
        "result": result,
        "evidence": evidence,
        "previous_trust": old_score,
        "updated_trust": new_score,
        "change": new_score - old_score
    }

    agent["trust"] = new_score

    return record
