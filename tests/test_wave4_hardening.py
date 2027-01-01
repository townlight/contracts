from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import IntegrityError, OperationalError

from townlight_contracts import main as contracts_main


@pytest.mark.parametrize("blank", ["", "   ", "\t\n"])
def test_blank_registry_db_url_treated_as_unconfigured(
    monkeypatch: pytest.MonkeyPatch, blank: str
) -> None:
    monkeypatch.setenv("TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL", blank)
    assert contracts_main._registry_database_url() is None


def test_registry_db_url_strips_whitespace(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL", "  sqlite:///./contracts.db  ")
    assert contracts_main._registry_database_url() == "sqlite:///./contracts.db"


def test_integrity_and_sqlalchemy_errors_map_to_409_and_503(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("TOWNLIGHT_CONTRACTS_STAFF_API_KEY", "test-staff-key")
    monkeypatch.setenv("TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL", "sqlite:///:memory:")
    headers = {
        "X-Townlight-Contracts-Role": "staff",
        "X-Townlight-Contracts-Staff-Key": "test-staff-key",
    }

    class _ConflictRepo:
        def get_contract(self, _contract_id: str) -> None:
            raise IntegrityError("INSERT", {}, Exception("dup"))

    class _DownRepo:
        def get_contract(self, _contract_id: str) -> None:
            raise OperationalError("SELECT", {}, Exception("down"))

    client = TestClient(contracts_main.app, raise_server_exceptions=False)
    monkeypatch.setattr(contracts_main, "_get_registry_repository", lambda: _ConflictRepo())
    r409 = client.get("/api/v1/townlight_contracts/registry/c-1", headers=headers)
    assert r409.status_code == 409

    monkeypatch.setattr(contracts_main, "_get_registry_repository", lambda: _DownRepo())
    r503 = client.get("/api/v1/townlight_contracts/registry/c-1", headers=headers)
    assert r503.status_code == 503
