# MP02B implementation candidate — evidence
Baseline archive ElectroHome-MP02A-current.zip (Git archive commit f36b1c0e8bf9e22b378ee4ec29d2a1ae89114fd0). Owner previously supplied 40 local checks and confirms CI success; not independently viewed. No Git mutations. Source changes local only. Six dependency files unchanged.

Executed in Linux Python 3.13.5 (FastAPI 0.128.2, Starlette 0.50.0, Pydantic 2.13.5, SQLAlchemy 2.0.50, Alembic 1.18.4, pytest 9.0.2):
- `cd services/api && python -m pytest -q`: 56 passed (40 previous + 16 new). First run exposed surrogate diagnostic mismatch; fixed parser to check strings before Pydantic, rerun PASS. No DB success mocked.
- `python -m unittest discover -s tests/verification -v`: 3 passed (fixture FAIL/BLOCKED lines are intentional subprocess test cases).
- `PYTHONPATH=packages/project-schema:packages/electrical-core python -m electrohome_schema.export --root . --check`: PASS.
- `python -m compileall -q services/api/app services/api/migrations tests/integration`: PASS.
- `alembic upgrade head --sql` and `alembic downgrade 0002_project_revisions:0001_initial --sql`: generated SQL, not executed on PostgreSQL. The downgrade is destructive to project tables; not a live rollback instruction.

| Requirement | Evidence/status |
|---|---|
| MP02-05 / SRC-T06-R02/R04/R05, SRC-P033 | READY implementation; real DB-01..08 NOT_RUN here |
| MP02-06 / SRC-P030/P033 | HTTP validation/error/OpenAPI unit tests PASS locally; real create/update/read/history NOT_RUN here |
| MP02-09 | Local unit checks above; Windows locked environment, Ruff, full Docker, audits, browser E2E and remote CI for new commit NOT_RUN |
| MP02-07/10 | UI and final acceptance not completed |

No Docker, PostgreSQL server, psycopg or Ruff available here; no claims of actual concurrent writer, rollback or real DB test PASS. Evidence files packaged outside repo for Owner review. No numerical solver/golden solver execution; no gate acceptance. Prior audit vulnerabilities and warning history remain as recorded; repeat checks on new commit. See ADR-003 and API spec for design choices and limitations.
