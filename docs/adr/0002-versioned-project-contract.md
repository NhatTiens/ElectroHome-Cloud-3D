# ADR-002 (MP02 proposed): versioned project data and electrical graph
Status: implemented locally; pending Owner review and locked-environment verification. Date: 2026-12-01.

Context: SRC-T06-R02–R05, SRC-P030/P033, SRC-T07-R02–R04. Preserve modular monolith and the accepted v0.1.0 tag. No numerical solver in this change.

Decision: Python Pydantic v2 is the single structural and semantic authority. Generate JSON Schema and TypeScript structural types (not a separate validator). Use explicit version 1.0.0, stable lowercase UUID string IDs, SI fields, scoped ports and UTC microsecond timestamps. Graph diagnostics are transport independent; data integrity rejects invalid references but incomplete topology is represented by diagnostics. A project embeds definition snapshots so future persistence can retain old definition versions; immutability across revisions is a persistence requirement, not enforced by this increment. Canonical JSON is server-side Python version-specific; object keys sorted, list order meaningful, negative zero normalized. No claim of RFC 8785 interoperability.

Packages are source directories on Python path; existing pytest discovery uses relative paths. Compose adds two restricted local named build contexts for these modules (not the whole repository). API adapter imports both. Docker build verification is pending on Windows; manual docker builds must supply the two named contexts. No dependency, database schema or production endpoint changes in 02A.

Alternatives: copy models into API and TS manually (rejected: duplication), new package build/registry dependencies (deferred: unnecessary for source monorepo), generic unvalidated JSON dictionaries (rejected: weak contract).

Consequences: new Pydantic version or export schema changes require explicit contract drift review; cross-field constraints remain Python-only. Backend is the eventual authoritative validation service; browser TS cannot prove data is valid. 1 MiB raw snapshot and 50k entities are conservative development bounds, not performance guarantees. Review limits after profiling. Local org ID is data only, not authorization. No deployment outside loopback until auth, authorization, tenant isolation and engineering review.
