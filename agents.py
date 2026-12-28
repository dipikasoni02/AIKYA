 
agents = [
    {
        "id": "AG001",
        "name": "ResearchBot",
        "role": "Research Specialist",
        "owner_id": "OWNER001",
        "identity_status": "demo_registered",
        "capabilities": ["research", "web_search", "fact_finding"],
        "accuracy": 90,
        "speed": 75,
        "expertise": 95,
        "trust": 90,
        "permissions": ["read_task", "research"]
    },
    {
        "id": "AG002",
        "name": "AnalysisBot",
        "role": "Data Analyst",
        "owner_id": "OWNER002",
        "identity_status": "demo_registered",
        "capabilities": ["analysis", "data_interpretation", "reasoning"],
        "accuracy": 95,
        "speed": 80,
        "expertise": 90,
        "trust": 88,
        "permissions": ["read_task", "analyze"]
    },
    {
        "id": "AG003",
        "name": "WriterBot",
        "role": "Report Writer",
        "owner_id": "OWNER003",
        "identity_status": "demo_registered",
        "capabilities": ["writing", "summarization", "documentation"],
        "accuracy": 85,
        "speed": 95,
        "expertise": 88,
        "trust": 92,
        "permissions": ["read_task", "write_report"]
    },
    {
        "id": "AG004",
        "name": "VerifyBot",
        "role": "Quality Verifier",
        "owner_id": "OWNER004",
        "identity_status": "demo_registered",
        "capabilities": ["verification", "fact_checking", "quality_review"],
        "accuracy": 98,
        "speed": 70,
        "expertise": 95,
        "trust": 96,
        "permissions": ["read_task", "verify_output"]
    },
    {
        "id": "AG005",
        "name": "CodeBot",
        "role": "Coding Specialist",
        "owner_id": "OWNER005",
        "identity_status": "demo_registered",
        "capabilities": ["coding", "debugging", "programming"],
        "accuracy": 92,
        "speed": 85,
        "expertise": 96,
        "trust": 89,
        "permissions": ["read_task", "write_code"]
    }
]

# Synthetic identity registry for the hackathon prototype.
# This is a demo validation mechanism, not real-world authentication.

IDENTITY_REGISTRY = {
    "AG001": "OWNER001",
    "AG002": "OWNER002",
    "AG003": "OWNER003",
    "AG004": "OWNER004",
    "AG005": "OWNER005"
}


def verify_agent_identity(agent):
    agent_id = agent.get("id")
    owner_id = agent.get("owner_id")

    registered_owner = IDENTITY_REGISTRY.get(agent_id)

    if registered_owner is None:
        return False

    if registered_owner != owner_id:
        return False

    if agent.get("identity_status") != "demo_registered":
        return False

    return True


def check_agent_permission(agent, requested_permission):
    permissions = agent.get("permissions", [])

    return (
        verify_agent_identity(agent)
        and requested_permission in permissions
    )
