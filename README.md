# Containerized FastAPI App with Nginx, PostgreSQL & Redis

[[https://github.com/BigBabbyBolik/docker-nginx-app/actions/workflows/ci-cd.yml/badge.svg]](https://github.com/BigBabbyBolik/docker-nginx-app/actions/workflows/ci-cd.yml)

Production-like multi-container setup demonstrating containerization best practices, network isolation, and reverse proxy configuration.


## Architecture

```mermaid
flowchart LR
    Client([Client]) -->|HTTP :80| Nginx[Nginx Reverse Proxy]
    subgraph frontend [Frontend Network]
        Nginx -->|proxy_pass :8000| App[FastAPI App]
    end
    subgraph backend [Backend Network - Internal]
        App -->|SQL :5432| DB[(PostgreSQL 16)]
        App -->|Cache :6379| Redis[(Redis 7)]
    end

    ## CI/CD Pipeline
Automated via **GitHub Actions** (`.github/workflows/ci-cd.yml`):
- **Linting:** `hadolint` for Dockerfile, `ruff` for Python code.
- **Testing:** `pytest` unit tests with mocked DB/Redis clients.
- **Security:** `Trivy` vulnerability scan (blocks `HIGH`/`CRITICAL` fixable CVEs).
- **Delivery:** automatic build and push to GitHub Container Registry (`ghcr.io`).