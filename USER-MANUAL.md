<a id="townlight_contracts-user-manual"></a>

# Townlight Contracts User Manual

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


## For Non-Technical Users

Townlight Contracts helps city staff keep contract records, clause topics, expiration dates, renewal notes, public-records review notes, and export manifests organized. It can create a sample contract registry stub, flag clause topics, build expiration reminders, summarize renewal visibility, and assemble a public-records export checklist.

## In the Windows suite

Register executed agreements, store their signed PDFs, and track staff-entered renewal deadlines. Install the [signed Townlight Windows beta 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and choose the profile labeled Townlight Inspections candidate (it installs all 23 modules). See the [staff operating guide](https://townlight.github.io/manuals/windows-staff-workflows.html#contracts). The package examples below describe the standalone development interface.

Current state: `0.2.1` contract repository foundation plus registry persistence release. Townlight Contracts can optionally save contract registry and renewal visibility records when IT configures `TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL`. Townlight Contracts does not provide official legal interpretation, legal advice, live contract management platforms, live LLM calls, contract execution workflows, renewal approvals, or contract system-of-record updates. Staff own every decision.

## For IT and Technical Staff

Townlight Contracts is a FastAPI Python package pinned to `townlight-core==1.3.0.dev7`. The current runtime exposes:

- `GET /`
- `GET /health`
- `GET /townlight_contracts`
- `POST /api/v1/townlight_contracts/registry`
- `GET /api/v1/townlight_contracts/registry/{contract_id}`
- `POST /api/v1/townlight_contracts/clauses/lookup`
- `POST /api/v1/townlight_contracts/expirations`
- `POST /api/v1/townlight_contracts/renewals/summary`
- `GET /api/v1/townlight_contracts/renewals/{contract_id}`
- `POST /api/v1/townlight_contracts/export`

Run:

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

Set `TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL` to enable local SQLAlchemy-backed contract registry and renewal visibility records. If the variable is not set, Townlight Contracts keeps deterministic stateless behavior and retrieval endpoints return actionable configuration guidance.

## Architecture

```mermaid
flowchart LR
  Staff["Clerk / legal / finance / department managers"] --> ContractsApp["Townlight Contracts"]
  ContractsApp --> Core["Townlight Core 1.3.0.dev7"]
  ContractsApp -. planned file links .-> Records["Townlight Records"]
  ContractsApp --> Export["Public-records export checklist"]
```

Townlight Contracts depends on Townlight Core. Townlight Core does not depend on Townlight Contracts. Townlight Contracts v0.2.1 uses deterministic sample contract data plus optional local registry persistence; live contract management platforms, Townlight Records file links, staff review queues, and production contract-system integrations are future work.

## Upgrading standalone PostgreSQL data

Stop the old service and back up its PostgreSQL database. In the same database,
verify that the old schema exists and the new schema does not. Ask the database
owner to rename the existing application schema to the new name in one
transaction, then start the upgraded service and check that existing records
are present. The operation keeps the tables and data in the same database.
SQLite files require no schema rename.


## Standalone staff API authentication

The standalone `/api/v1/townlight_contracts/` endpoints require `X-Townlight-Contracts-Role: staff` and `X-Townlight-Contracts-Staff-Key: <configured secret>`. Set `TOWNLIGHT_CONTRACTS_STAFF_API_KEY` in the service environment; never place the secret in URLs or public examples. Missing configuration returns 503; missing, invalid or non-staff credentials return 403. Health and the deterministic sample page remain public. This reuses Core's staff-key contract and is not individual staff-account administration.

The installed Windows suite uses its existing named staff sessions and role checks, rather than this standalone API.

## Agent-Ready Standard v1.0

### For Non-Technical Users

Townlight Contracts publishes a small public discovery surface for automated assistants: `/robots.txt`, `/llms.txt`, and a read-only OpenAPI description at `/api/v1/public/openapi.json`. Public agents can read the root status JSON and the public contract-support page at `/townlight_contracts`. AI model training crawlers are off by default.

Staff can turn public-agent access on or off and set a per-minute rate limit through the authenticated Agent Access API (`/api/v1/agent/policy`). These Agent Access controls are part of the unreleased standalone service API on `main`, not the Windows app. Turning public-agent access off also pauses the shared public routes (`/` and `/townlight_contracts`) for human visitors until it is turned back on; `/health` and `/robots.txt` stay available, and the staff-only contract API routes keep working. Delegated agent access is off until a staff operator mints a scoped token and enables it. The staff-only contract API routes (`/api/v1/townlight_contracts/*`), Agent Access controls, and API documentation pages and blocked docs paths are blocked for delegated agent tokens. The staff API routes require the `X-Townlight-Contracts-Staff-Key` staff key matching `TOWNLIGHT_CONTRACTS_STAFF_API_KEY` plus `X-Townlight-Contracts-Role: staff`; `POST /api/v1/townlight_contracts/registry` and `POST /api/v1/townlight_contracts/renewals/summary` persist a record when `TOWNLIGHT_CONTRACTS_REGISTRY_DB_URL` is configured (stateless otherwise).

### For IT and Technical Staff

- Discovery endpoints: `GET /robots.txt`, `GET /llms.txt`, `GET /api/v1/public/openapi.json`.
- Public routes (policy and shared per-client rate limit): `GET /` and `GET /townlight_contracts`; `GET /health` and `GET /robots.txt` are exempt.
- Staff-only contract API routes (agent tokens blocked; not public and not rate-limited; staff-key required): `POST /api/v1/townlight_contracts/registry`, `GET /api/v1/townlight_contracts/registry/{contract_id}`, `POST /api/v1/townlight_contracts/clauses/lookup`, `POST /api/v1/townlight_contracts/expirations`, `POST /api/v1/townlight_contracts/renewals/summary`, `GET /api/v1/townlight_contracts/renewals/{contract_id}`, `POST /api/v1/townlight_contracts/export`.
- Operator controls (human operator staff-key session: `X-Townlight-Contracts-Staff-Key` matching `TOWNLIGHT_CONTRACTS_STAFF_API_KEY` plus `X-Townlight-Contracts-Role: staff`; unconfigured key 503, wrong role or missing/invalid key 403; API-only on unreleased `main`, dedicated UI/CLI pending): `GET/PUT /api/v1/agent/policy`, `GET/POST /api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `GET /api/v1/agent/audit`.
- API docs and blocked docs paths (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`): agent tokens blocked.
- Reverse proxy: run uvicorn with `--proxy-headers --forwarded-allow-ips=<gateway IP>` (never `*`) so the per-client rate limit uses real client addresses instead of one shared gateway bucket; untrusted peers cannot rotate `X-Forwarded-For`.
- Delegated MCP endpoint: `POST /api/v1/agent/mcp` (JSON-RPC 2.0; default off; scoped `Authorization: Bearer tl_agent_...` tokens; tool `contracts_health`).
- Environment defaults: `TOWNLIGHT_CONTRACTS_PUBLIC_AGENTS_ENABLED` (default true), `TOWNLIGHT_CONTRACTS_AI_TRAINING_ALLOWED` (default false), `TOWNLIGHT_CONTRACTS_DELEGATED_AGENTS_ENABLED` (default false), `TOWNLIGHT_CONTRACTS_AGENT_RATE_LIMIT_PER_MINUTE` (default 60), `TOWNLIGHT_CONTRACTS_AGENT_ACCESS_PATH` (sidecar path). Invalid boolean values fail closed; invalid rate-limit values fall back to 60; once the sidecar exists, it wins over environment defaults.
- See `docs/AGENT-API.md` for the full route and policy reference, and `install-manifest.json` for the Windows 1.13.0.3 Level 1 manifest.

### Architecture

```mermaid
flowchart LR
  Agent["Public agent or delegated MCP agent"] --> Disc["Discovery: /robots.txt, /llms.txt, /api/v1/public/openapi.json"]
  Disc --> Public["Public routes: /, /health, /townlight_contracts"]
  Agent --> MCP["POST /api/v1/agent/mcp (scoped Bearer token, default off)"]
  Operator["Human operator (staff key)"] --> Controls["Agent Access API: policy, tokens, audit"]
  Controls --> Sidecar["Agent Access sidecar (policy, tokens, audit log)"]
  Sidecar --> Policy["Public-agent OFF switch and shared rate limit"]
  Policy --> Public
  Sidecar --> MCP
```
