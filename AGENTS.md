<a id="townlight_contracts-agent-contract"></a>

# Townlight Contracts Agent Contract

## Source of Truth

- Upstream suite spec: `townlight/townlight/docs/CivicSuiteUnifiedSpec.md`, especially the Townlight Contracts catalog entry and suite-wide non-negotiables.
- Townlight Contracts supports central contract registry stubs, clause topic lookup, expiration tracking, renewal visibility, and public-records-aware export checklists.
- Staff own every decision.

## Hard Boundaries

- Townlight Contracts never interprets legal obligations, approves renewals, executes contracts, provides legal advice, or updates a contract system of record.
- Townlight Contracts v0.2.0 must not call live LLMs or live contract management platforms.
- Clause lookups, renewal visibility, and records exports must be marked staff-review-required where applicable.
- Townlight Contracts depends on Townlight Core; Townlight Core must never depend on Townlight Contracts.
- Townlight Contracts may reference Townlight Procurement and Townlight Records concepts only through released contracts or deterministic sample data in v0.2.0.

## Verification

Run `bash scripts/verify-release.sh` before every push or release.

- Agent-Ready Standard v1.0 changes must keep `install-manifest.json`, `docs/AGENT-API.md`, `docs/llms.txt`, live `/llms.txt`, and `tests/test_agent_ready.py` in sync, and must pass the `agent-manifest` CI job.

## CHECK TESTS TWICE RULE (Scott, Dec 10 2026) - every project, every agent, every time

Check every test twice before you run it, dispatch it, or build on it. Every time. No exceptions.
- Check 1: re-read the test against the code it tests. At each step: what process is running, what state exists, what happened just before (stops, restarts, in-memory vs saved state, timing, machine load).
- Check 2: confirm it another way before spending CI time, a long run, or money: a local run, a fixture test, or a written step-by-step trace.
- Only then run it. In your report, say what each check covered.
- Why: bad tests cost Scott time, usage, effort and money (Dec 10 2026: two rounds of hour-long CI exit runs failed only because of test mistakes a careful trace would have caught).
- Put this rule in every brief, handoff and prompt that you give to another agent.
