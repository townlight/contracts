"""Configure explicit credentials and test isolation for Contracts tests."""
import os
import tempfile
from pathlib import Path

import pytest

os.environ.pop("TOWNLIGHT_PROFILE_ROOT", None)
os.environ.pop("TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL", None)
os.environ.pop("TOWNLIGHT_CONTRACTS_PUBLIC_AGENTS_ENABLED", None)
os.environ.pop("TOWNLIGHT_CONTRACTS_AI_TRAINING_ALLOWED", None)
os.environ.pop("TOWNLIGHT_CONTRACTS_DELEGATED_AGENTS_ENABLED", None)
os.environ.pop("TOWNLIGHT_CONTRACTS_AGENT_RATE_LIMIT_PER_MINUTE", None)
os.environ["TOWNLIGHT_CONTRACTS_AGENT_ACCESS_PATH"] = str(
    Path(tempfile.gettempdir())
    / "townlight-agent-access"
    / f"townlight-contracts-test-{os.getpid()}.json"
)
os.environ.setdefault("TOWNLIGHT_CONTRACTS_TESTING", "1")

import townlight_contracts.main as main_module


@pytest.fixture(autouse=True)
def configured_contracts_staff_key(monkeypatch):
    monkeypatch.setenv("TOWNLIGHT_CONTRACTS_STAFF_API_KEY", "test-only-key")


@pytest.fixture(autouse=True)
def _reset_public_rate_limiter():
    limiter = getattr(main_module.app.state, "public_rate_limiter", None)
    if limiter is not None:
        limiter.reset()
    yield
