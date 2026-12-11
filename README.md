# Containerized FastAPI App with Nginx, PostgreSQL & Redis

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