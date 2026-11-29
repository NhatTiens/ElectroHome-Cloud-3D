# Infrastructure
Compose at repository root is the single deployment entry point. Local only. PostgreSQL is on the private data network with persistent storage. No paid cloud or GPU, Redis, Kubernetes or workers yet. Pin image tags; digest lock and image scan pending Docker access. Never use `down -v` for routine shutdown.
