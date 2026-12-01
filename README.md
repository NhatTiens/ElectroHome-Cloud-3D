# ElectroHome Cloud 3D
Initialization candidate `0.1.0`, G0.0–G0.1 **local verification PASS; final acceptance pending**, not accepted. No engineering solver, 3D engine or cloud resources are implemented. The dashboard displays actual API responses. Read AGENTS.md, PROJECT_STATE.md, TASKS.md, HANDOVER.md first. Official DOCX and full source transcription in docs/reference; requirements-matrix.csv contains 366 product IDs.

## Windows 10/11 (PowerShell)
Prerequisites: Git, Node.js 22.16+ in major 22, npm 10, Python 3.13, Docker Desktop with Linux containers / WSL2 and Docker Compose (verified v5.1.4), Internet access to registries. Open PowerShell in extracted repository. No system install is performed by this repo. If there is already a Git repository, inspect and merge carefully rather than overwriting it.

```powershell
git --version
node --version
npm --version
python --version
docker --version
docker compose version
# Only if no existing .git directory:
git init -b main
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```
Set `POSTGRES_PASSWORD` to a new strong random password; keep it private. Never add .env to Git. If .env already exists, do not overwrite it. Keep the same credentials for an existing DB volume.

## Recommended: automated verification (01B)

With Docker Desktop running, Python 3.13, Node 22 and network access, from repository root:

```powershell
py -3.13 scripts/verify_initialization.py
```

The runner uses temporary isolated Python environments, generates real missing npm and universal hashed Python locks (uv 0.10.0), installs dependencies, checks manifest/pip consistency, runs lint/tests/build/audits, builds Compose and verifies real DB/migration and browser traffic. Existing lockfiles are retained and validated; if stale, review/regenerate explicitly, never delete without review. It does not install system software, create .env, commit/push, start paid cloud resources, or approve a gate. Docker services remain running; data volume is preserved. Logs and `results.json` go in `docs/evidence/verify-*/`. Inspect them for sensitive data before sharing; redaction is best effort. Exit 1 means one or more local checks did not pass. Exit 0 is not remote CI or owner acceptance.

Required locks (created and supplied from the verified Windows workspace; do not overwrite with old archive):
- `apps/web/package-lock.json`
- `services/api/requirements.lock.txt` (runtime)
- `services/api/requirements-dev.lock.txt` (dev, constrained by runtime)

If installing manually, use an isolated tooling venv with `uv==0.10.0` and generate the missing locks using `uv pip compile requirements.txt --universal --python-version 3.13 --generate-hashes -o requirements.lock.txt` and `uv pip compile requirements-dev.txt --universal --python-version 3.13 --generate-hashes -c requirements.lock.txt -o requirements-dev.lock.txt` in services/api. Use `pip install --require-hashes -r requirements-dev.lock.txt`. Dockerfile requires the runtime lock, with no unpinned fallback. Run the verifier to capture evidence. Windows clean installation, compatibility checks and both audits passed in the reviewed run. Keep exact lockfiles; re-run after changes.

Dashboard http://127.0.0.1:8080 ; OpenAPI UI http://127.0.0.1:8000/docs. `/health` means process alive, `/ready` only returns 200 after a successful DB query. `docker compose logs api web db` for troubleshooting; don't publish logs with secrets. `docker compose down` stops services and retains volume. Never routinely use `down -v` (deletes DB).

## Optional API-only local run (without database)
From services/api after installing Python dependencies: `.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000`. Liveness works; readiness correctly returns 503 if database unconfigured. From apps/web after npm ci: `npm run dev`; navigate to Vite's displayed localhost URL. This is a partial development mode, not full acceptance.

## Acceptance / support
See CHECKLIST.md and docs/evidence. GitHub Actions workflow is provided but not executed; requires an authorized remote and verified lockfiles. No paid resources or deployment to Internet. Do not advance to G0 schema/solver before Owner accepts initialization. For future migrations, back up first and test rollback in staging. Initial downgrade drops platform_metadata only; never use on live data without review. No safety or cost claims.

## 01D acceptance
40/42 local verifier results PASS; CI and Owner acceptance NOT_RUN. Read docs/acceptance/01D-evidence-review.md. No release or Gate G0 acceptance yet. Keep raw logs and ZIP exports local unless separately reviewed; do not publish them by default.

## Current acceptance status (supersedes 01D candidate above)
Initialization accepted by Owner, CI observed successful for 16f3021. Final documentation commit/CI and internal tag pending. See docs/acceptance/01D-final-acceptance.md and docs/prompts/MASTER_PROMPT_02.md. Gate G0 not accepted.

## MP02A — schema foundation (candidate)
Current baseline v0.1.0 is tagged. Candidate has no new user-facing project workflow yet; existing dashboard remains intact. Run `py -3.13 scripts/verify_initialization.py` from root on Windows with Docker Engine running. Backend pytest now includes schema/graph and generated contract checks. The API Dockerfile uses Compose named build contexts; use `docker compose build api` rather than standalone docker build. No migration changes. See docs/acceptance/MP02A-baseline-and-evidence.md and docs/specs/.

## MP02B local project API (candidate)
See `docs/specs/project-api-v1.md` and `docs/adr/0003-local-project-revision-storage.md`. Compose startup upgrades to migration 0002; back up real DB first and never downgrade/delete the Owner volume for a test. Full verifier runs new real PostgreSQL/HTTP integration in a generated isolated schema. UI remains the existing dashboard. No solver or production authentication.
