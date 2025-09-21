"""DeepAgents package initialization.

Ensures environment variables from the project `.env` are loaded at import time
so that all agents, tools, and subagents can access them regardless of the
current working directory.
"""

from __future__ import annotations

# Load environment variables early
try:
    from pathlib import Path
    from dotenv import load_dotenv  # type: ignore

    # This file lives at: deepagents/src/deepagents/__init__.py
    # We want the .env at:   deepagents/.env  (two directories up)
    here = Path(__file__).resolve()
    candidates = [
        here.parents[2] / ".env",  # deepagents/.env
        here.parent / ".env",       # deepagents/src/deepagents/.env (fallback)
        Path.cwd() / ".env",        # CWD (fallback if running elsewhere)
    ]

    for env_path in candidates:
        if env_path.exists():
            load_dotenv(env_path, override=False)
            break
except Exception:
    # If dotenv isn't available or any error occurs, continue without blocking startup.
    pass

from deepagents.agent.graph import create_deep_agent, async_create_deep_agent
from deepagents.utils.interrupt import ToolInterruptConfig
from deepagents.agent.state import DeepAgentState
from deepagents.subagents.base.sub_agent import SubAgent
from deepagents.agent.model import get_default_model
from deepagents.agent.builder import (
    create_configurable_agent,
    async_create_configurable_agent,
)
