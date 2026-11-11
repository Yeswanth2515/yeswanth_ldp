from agents.sequential_agent import run_sequential
from agents.parallel_agent import run_parallel
from agents.supervisor_agent import run_supervisor
from agents.hierarchical_agent import run_hierarchical
from agents.handoff_agent import run_handoff
from agents.collaborative_agent import run_collaborative


AGENT_CONFIG = {
    "sequential": {
        "name": "Sequential Agents",
        "short_name": "Sequential",
        "description": "Research → Writer → Reviewer. Each agent receives the previous agent's output.",
        "placeholder": "Example: Benefits of Artificial Intelligence in Education",
    },
    "parallel": {
        "name": "Parallel Agents",
        "short_name": "Parallel",
        "description": "Independent agents analyze the same product reviews concurrently.",
        "placeholder": "Example: Smartphone. Reviews: camera is excellent; battery drains quickly; display is bright...",
    },
    "supervisor": {
        "name": "Supervisor / Orchestrator",
        "short_name": "Supervisor",
        "description": "A supervisor delegates work to Hotel, Places and Budget agents, then synthesizes their results.",
        "placeholder": "Example: Plan a 3-day Ooty trip with ₹20,000 budget, nature, sightseeing and waterfalls.",
    },
    "hierarchical": {
        "name": "Hierarchical Agents",
        "short_name": "Hierarchical",
        "description": "A main supervisor coordinates department supervisors, who coordinate specialized workers.",
        "placeholder": "Example: E-commerce business: sales fell 10%, revenue changed, customers report delivery issues...",
    },
    "handoff": {
        "name": "Handoff Agents",
        "short_name": "Handoff",
        "description": "A support router classifies the request and hands it to Billing, Technical or General Support.",
        "placeholder": "Example: I was charged twice for my subscription.",
    },
    "collaborative": {
        "name": "Collaborative Agents",
        "short_name": "Collaborative",
        "description": "A Developer creates code, parallel reviewers provide feedback, and the Developer improves it.",
        "placeholder": "Example: Build a Python program to manage student marks and calculate grades.",
    },
}


RUNNERS = {
    "sequential": run_sequential,
    "parallel": run_parallel,
    "supervisor": run_supervisor,
    "hierarchical": run_hierarchical,
    "handoff": run_handoff,
    "collaborative": run_collaborative,
}


def run_agent(agent_type: str, message: str) -> str:
    if agent_type not in RUNNERS:
        raise ValueError(f"Unknown agent type: {agent_type}")

    return RUNNERS[agent_type](message)
