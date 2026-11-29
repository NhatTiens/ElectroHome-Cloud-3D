# 01D evidence review — Windows initialization

Reviewed supplied archives (ZIP CRC integrity PASS), not a fresh Windows execution. Run `verify-20261129T182331424613Z` (UTC), 30/11/2026 01:23:31 Vietnam time. 40 PASS, 0 FAIL, 0 BLOCKED, 2 NOT_RUN. 38 PASS entries have corresponding exit=0 logs; python-version is recorded in platform.txt and npm-lock is a retained-lock record corroborated by npm-ci.txt and the uploaded lock. All 42 status records below. No remote run or Owner sign-off.

| Archive | SHA-256 |
|---|---|
| verification-evidence-final.zip | `036867132f99cde57453bec8858187c01df6cd6670b6e6761ec622a147a565c7` |
| verified-dependencies.zip | `c9c283381403be15486222f42bd85daae415785370f0d0ded975a44e06e10c21` |

## Verified dependency snapshot (uploaded bytes)

| Path | SHA-256 |
|---|---|
| `apps/web/package.json` | `d2945c93c7b77192d02533e06b0eb7fcf06389c5fffda91e174f86749c1ec789` |
| `apps/web/package-lock.json` | `0290c29ad8219d23cb4724f5a684eceb2598de64026dfd168877d3bfa994aca5` |
| `services/api/requirements.txt` | `6dc27ae35f4e4e7035788ac0cfa80cbe1b5369ec784961329184fb631804ffcb` |
| `services/api/requirements-dev.txt` | `e8a30743e5881713eb3e20e00e51fea0d60d50a527fe15f605459b8949d3bbaa` |
| `services/api/requirements.lock.txt` | `75b518f4893bffe689df9582f6454d1db29b976dca1aca127116d17bafa0428d` |
| `services/api/requirements-dev.lock.txt` | `fd620afa60ee4a273666da8da52d5d6a2b4dd620aa6ffef18b7bb01db0b55d3d` |

Npm lockfile v3, 310 package entries including root; direct pins match manifest and locked versions. Python runtime 24 pinned entries / 531 hash entries; dev 34 pinned entries / 567 hash entries. Each entry has hashes. Python runtime/dev manifest logs agree with uploaded pins. Actual Windows clean install/manifest/pip checks PASS. Hashes recorded now, not at original execution. No source tree or commit hash provided; uploaded archives cannot prove exact execution inputs or current unchanged workspace.

## Test observations
- Frontend 4 tests PASS; build Vite 6.4.6; npm audit zero vulnerabilities.
- Backend 6 tests PASS with one StarletteDeprecationWarning (`httpx` with TestClient). Python audit no known vulnerabilities. Track B09, no suppression.
- Verifier 3 tests PASS; intentional FAIL/BLOCKED fixture messages expected. Playwright 1 test PASS; real DB/migration and smoke PASS. Three containers healthy, localhost web/API; database no host mapping.
- Secret-check PASS for 299 text files, limited patterns. Archive pattern scan (private key, common tokens, credential-in-URL) had no matches, not exhaustive; raw logs contain local paths and should not be published by default. No commits/remote reported by Owner; review staged contents before authorization.

## Results (from uploaded results.json)
| Step | Status | Evidence |
|---|---|---|
| python-version | PASS | platform.txt |
| git-version | PASS | git-version.txt |
| node-version | PASS | node-version.txt |
| npm-version | PASS | npm-version.txt |
| node-engine | PASS | node-engine.txt |
| docker-version | PASS | docker-version.txt |
| compose-version | PASS | compose-version.txt |
| npm-lock | PASS | results.json + npm-ci.txt |
| npm-ci | PASS | npm-ci.txt |
| frontend-lint | PASS | frontend-lint.txt |
| frontend-types | PASS | frontend-types.txt |
| frontend-unit | PASS | frontend-unit.txt |
| frontend-build | PASS | frontend-build.txt |
| npm-audit | PASS | npm-audit.txt |
| tools-venv | PASS | tools-venv.txt |
| tools-install | PASS | tools-install.txt |
| python-runtime-lock | PASS | python-runtime-lock.txt |
| python-dev-lock | PASS | python-dev-lock.txt |
| runtime-venv | PASS | runtime-venv.txt |
| runtime-install | PASS | runtime-install.txt |
| runtime-pip-check | PASS | runtime-pip-check.txt |
| runtime-manifest | PASS | runtime-manifest.txt |
| dev-venv | PASS | dev-venv.txt |
| dev-install | PASS | dev-install.txt |
| dev-pip-check | PASS | dev-pip-check.txt |
| dev-manifest | PASS | dev-manifest.txt |
| backend-lint | PASS | backend-lint.txt |
| backend-unit | PASS | backend-unit.txt |
| python-audit | PASS | python-audit.txt |
| git-worktree | PASS | git-worktree.txt |
| secret-check | PASS | secret-check.txt |
| compose-config | PASS | compose-config.txt |
| docker-build | PASS | docker-build.txt |
| compose-up | PASS | compose-up.txt |
| compose-ps | PASS | compose-ps.txt |
| db-integration | PASS | db-integration.txt |
| smoke | PASS | smoke.txt |
| playwright-install | PASS | playwright-install.txt |
| playwright-e2e | PASS | playwright-e2e.txt |
| verifier-tests | PASS | verifier-tests.txt |
| github-actions | NOT_RUN | results.json |
| owner-acceptance | NOT_RUN | results.json |
