# Security
Development only: web and API bind loopback, DB has no host mapping; internal DB network, same-origin proxy. Set POSTGRES_PASSWORD in untracked .env; startup requires nonempty password. Never log DATABASE_URL or credentials; errors use safe code and correlation ID; no auth/business data implemented. Do not expose to Internet. Future auth/tenant isolation, MFA, upload validation, TLS, rate limits, backup/restore, payment replay, licensing and privacy are mandatory per source §09. Dependency audit/secret scan/CI still required before release. Report vulnerabilities privately to Owner; no security certification.

## 01D reviewed security evidence
- npm audit --audit-level=low: exit 0, found 0 vulnerabilities; pip-audit against hashed dev lock: exit 0, no known vulnerabilities. These are point-in-time results, not certification.
- Secret scan: 299 text files, high-confidence patterns and ignore checks PASS; no exhaustive history/binary/password review. No commits yet per Owner. Review staged files before first commit. Keep .env, personal paths/logs, exported ZIPs and other confidential artifacts out of remote unless expressly approved and sanitized. Do not use force audit fixes or audit ignores.
- No production exposure, tenant/auth/payment controls not implemented. GitHub Actions still NOT_RUN.

## Final review (supersedes pending CI statement)
Private main pushed; CI screenshot success. Owner reported precommit scan PASS (77 text files) and .env ignored. Not an exhaustive audit or independent review. Do not share raw logs/ZIPs. Review three CI warnings and staged content before final tag. No production exposure or certification.

## MP02A security boundary
Strict model, finite values, bounded UTF-8 parsing, duplicate key checks, reference validation. These are data guards, not authentication or public HTTP rate/body limits. No new public endpoints, production auth or secret handling. Re-run audits and secret check on updated workspace; earlier baseline audits do not certify new code.

## MP02B limitations
Local-only fixed org context is not auth; keep loopback ports and private DB. No user-supplied REVIEWED claims accepted. Bound snapshot input to 1 MiB; reject duplicate keys, nonfinite numbers, invalid Unicode and structural data. Error envelope avoids raw payload; API logs request ID/method/status. SHA-256 integrity not signing, privileged DB modifications still possible. No production authorization, quotas or retention; no claim of full security audit. Backup database before migration; no automatic downgrade on real data.
