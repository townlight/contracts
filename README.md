<a id="townlight_contracts"></a>

# Townlight Contracts

Townlight Contracts is the Townlight module for central contract registry support, clause topic lookup, expiration tracking, renewal visibility, and public-records-aware exports. [A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now).

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.3 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Earlier releases

### Windows 1.9.1.1 historical Station recorder release

Windows 1.9.1.1 improved the clerk workflows for Records, Meetings, and Code, added Open Hall icons, and fixed the ten-second Station preview.

[Release and downloads](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.9.1.1) · [Acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.1.1/ACCEPTANCE-Windows-1.9.1.1.md).

## Earlier release: shared meeting imports · Windows 1.8.1.1

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

[All 31 sources, formats and handoffs](https://townlight.github.io/manuals/meeting-imports.html) · [Installed acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.8.1.1/ACCEPTANCE-Windows-1.8.1.1.md).

Windows 1.9.1.1 contained Station 0.4.4, Records 1.8.0.dev4, Townlight Runtime 0.3.3 and Meetings 1.0.6. The release acceptance summary identifies the verified workflows and the builds that produced the evidence.


## In the Windows suite

Register executed agreements, store their signed PDFs, and track staff-entered renewal deadlines. Install the [signed Townlight Windows beta 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and choose the profile labeled Townlight Inspections candidate (it installs all 23 modules). See the [staff operating guide](https://townlight.github.io/manuals/windows-staff-workflows.html#contracts). The package examples below describe the standalone development interface.

Current state: **v0.2.1 contract repository foundation plus registry persistence release**. This repo ships a FastAPI package, health/root endpoints, documentation gates, deterministic sample contract registry, clause topic lookup, expiration tracking helper, renewal visibility helper, optional database-backed contract registry and renewal visibility records, public-records export checklist, and accessible public sample UI at `/townlight_contracts`, aligned to `townlight-core==1.3.0.dev6`. It does **not** ship live contract management platforms, official legal interpretation, legal advice, live LLM calls, contract execution workflows, or contract system-of-record integrations.

<a id="what-townlight_contracts-does"></a>

## What Townlight Contracts Does

- Create sample contract registry stubs and review notes.
- Persist contract registry and renewal visibility records when `TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL` is configured.
- Flag common clause topics for staff/legal review.
- Build expiration reminder plans.
- Summarize renewal visibility without approving renewals.
- Produce public-records-aware export checklists.
- Demonstrate a public contract-support UI at `/townlight_contracts`.

<a id="what-townlight_contracts-does-not-do"></a>

## What Townlight Contracts Does Not Do

- It does not interpret legal obligations.
- It does not approve renewals or execute contracts.
- It does not provide legal advice.
- It does not call live LLMs in v0.2.1.
- It does not replace a contract system of record.

## API Surface

- `GET /` returns the shipped/planned boundary.
- `GET /health` returns package and Townlight Core versions.
- `GET /townlight_contracts` returns the accessible public sample UI.
- `POST /api/v1/townlight_contracts/registry` returns a sample contract registry stub.
- `GET /api/v1/townlight_contracts/registry/{contract_id}` retrieves a persisted contract registry record when `TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL` is configured.
- `POST /api/v1/townlight_contracts/clauses/lookup` returns clause topic flags.
- `POST /api/v1/townlight_contracts/expirations` returns expiration reminders.
- `POST /api/v1/townlight_contracts/renewals/summary` returns renewal visibility items.
- `GET /api/v1/townlight_contracts/renewals/{contract_id}` retrieves a persisted renewal visibility record when `TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL` is configured.
- `POST /api/v1/townlight_contracts/export` returns a public-records export checklist.

## Optional Persistence

Set `TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL` to enable local SQLAlchemy-backed contract registry and renewal visibility records.

## Local Development

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

## Agent-Ready Standard v1.0

Townlight Contracts implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

- **Signed Windows release `townlight-windows-v1.13.0.3`:** Level 1. `install-manifest.json` describes the signed MSI, checksums, silent install, headless bootstrap, and `/health` probe; The MSI ships Townlight Contracts 0.2.1 with Townlight Core 1.3.0.dev4; choose the 'Townlight Inspections candidate' profile during installation.
- **Unreleased `main` (Townlight Core 1.3.0.dev6):** Level 3. Adds `/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`, operator-managed public-agent policy and per-client rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` (tool `contracts_health`), and a bounded persisted audit log.
- **Public routes:** `GET /health` (exempt), `GET /`, and `GET /townlight_contracts`.
- **Operator controls (API-only on unreleased `main`; dedicated UI/CLI pending):** `/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `/api/v1/agent/audit`, secured by the staff-key contract (`X-Townlight-Contracts-Staff-Key` matching `TOWNLIGHT_CONTRACTS_STAFF_API_KEY` plus `X-Townlight-Contracts-Role: staff`).
- **Human-only gates:** delegated agent Bearer tokens are blocked on the staff-only contract API routes (`/api/v1/townlight_contracts/*`), Agent Access controls, and API docs and blocked docs paths (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`). The staff API routes also require the staff-key contract; `POST /api/v1/townlight_contracts/registry` and `POST /api/v1/townlight_contracts/renewals/summary` persist a record when `TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL` is configured (stateless otherwise).
- Behind a reverse proxy, run uvicorn with `--proxy-headers --forwarded-allow-ips=<gateway IP>` (never `*`) so the per-client rate limit uses real client addresses instead of one shared gateway bucket.
- Turning public agent access off returns `403 public_agents_disabled` on the shared public routes (`/`, `/townlight_contracts`) and discovery (`/llms.txt`, `/api/v1/public/openapi.json`) for human visitors until it is turned back on; `/health`, `/robots.txt`, and the staff-only contract API routes keep working.
- See [docs/AGENT-API.md](docs/AGENT-API.md), [docs/llms.txt](docs/llms.txt), and [install-manifest.json](install-manifest.json).

## License

Code: Apache-2.0. See [LICENSE](LICENSE).
Documentation is CC BY 4.0.

## Standalone staff API authentication

The standalone `/api/v1/townlight_contracts/` endpoints require `X-Townlight-Contracts-Role: staff` and `X-Townlight-Contracts-Staff-Key: <configured secret>`. Set `TOWNLIGHT_CONTRACTS_STAFF_API_KEY` in the service environment; never place the secret in URLs or public examples. Missing configuration returns 503; missing, invalid or non-staff credentials return 403. Health and the deterministic sample page remain public. This reuses Core's staff-key contract and is not individual staff-account administration.

The installed Windows suite uses its existing named staff sessions and role checks, rather than this standalone API.
