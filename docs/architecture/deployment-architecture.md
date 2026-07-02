# Deployment Architecture

## Deployment Goals
- Containerized deployment for consistent environments
- Modular services for API, workers, database, cache, and reverse proxy
- Production readiness for Ubuntu-based infrastructure
- Secure, scalable, and observable deployment topology

## Target Topology
```mermaid
flowchart LR
    Client[Browser / Mobile] --> Nginx[Nginx]
    Nginx --> API[FastAPI API Containers]
    API --> DB[(PostgreSQL)]
    API --> Redis[(Redis)]
    API --> Workers[Celery Workers]
    Workers --> DB
    Workers --> Redis
    Workers --> Storage[Dataset Storage]
```

## Service Breakdown
- Nginx: TLS termination, reverse proxy, static asset serving
- FastAPI: application layer and API serving
- PostgreSQL: primary transactional database and vector data store
- Redis: caching, rate limiting, broker for Celery
- Celery: background jobs for recognition, reports, analytics, notifications
- Docker Compose: local and staging orchestration
- GitHub Actions: CI/CD pipeline and automated verification

## Environment Strategy
- Development: local Docker Compose deployment
- Staging: containerized environment with mirrored services
- Production: Ubuntu server with Docker Compose, managed storage, and secrets injection

## Storage Strategy
- Persistent volumes for PostgreSQL data
- Persistent volumes for uploaded datasets and processed images
- Secure object or filesystem storage for inference artifacts and exported reports

## Networking and Security
- Private internal network for application services
- Public access only through Nginx
- HTTPS-ready configuration with certificate mounting
- Secrets injected via environment variables and mounted secret files

## Operational Considerations
- Health checks for each container
- Automatic restarts for crashed services
- Log aggregation and monitoring hooks
- Backup and restore strategy for database and report assets
