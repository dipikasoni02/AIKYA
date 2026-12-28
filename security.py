
from agents import IDENTITY_REGISTRY


def simulate_impersonation(agent_id, claimed_owner_id):
    """Test whether a synthetic agent can impersonate another owner."""

    registered_owner = IDENTITY_REGISTRY.get(agent_id)

    if registered_owner is None:
        return {
            "attack": "Impersonation",
            "attempted": True,
            "blocked": True,
            "response": "Rejected: agent ID is not registered.",
            "reputation_impact": 0
        }

    if registered_owner != claimed_owner_id:
        return {
            "attack": "Impersonation",
            "attempted": True,
            "blocked": True,
            "response": "Rejected: owner identity does not match registry.",
            "reputation_impact": 0
        }

    return {
        "attack": "Impersonation",
        "attempted": True,
        "blocked": False,
        "response": "Identity accepted by the demo registry.",
        "reputation_impact": 0
    }


def detect_fake_reviews(reviews):
    """Flag duplicate or unverified synthetic reviews."""

    seen = set()
    results = []

    for review in reviews:
        agent_id = review.get("agent_id")
        content = review.get("content", "").strip().lower()
        verified = review.get("verified", False)

        flags = []

        if not verified:
            flags.append("Unverified review")

        review_key = (agent_id, content)

        if review_key in seen:
            flags.append("Duplicate review")
        else:
            seen.add(review_key)

        results.append({
            "agent_id": agent_id,
            "flags": flags,
            "rejected": bool(flags)
        })

    return results


def evaluate_work(work, required_fields):
    """Check whether a synthetic agent output is complete."""

    missing_fields = [
        field for field in required_fields
        if not work.get(field)
    ]

    passed = len(missing_fields) == 0

    return {
        "attack": "Bad Work",
        "attempted": True,
        "blocked": not passed,
        "passed": passed,
        "missing_fields": missing_fields,
        "response": (
            "Work passed the completeness check."
            if passed
            else "Work rejected: required information is missing."
        ),
        "reputation_impact": 0 if passed else -3
    }
