# Software Architecture

## Overview
The system follows a strict clean architecture with independent layers:

1. Presentation Layer
   - React 18 + TypeScript + Vite + Tailwind CSS + Shadcn UI
2. API Layer
   - FastAPI routers, dependency injection, validation, exception handling
3. Service Layer
   - Domain orchestration, business rules, workflow coordination
4. Repository Layer
   - SQLAlchemy 2.x repositories and query abstractions
5. Database Layer
   - PostgreSQL with UUID keys, indexes, and pgvector
6. AI Layer
   - ONNX Runtime, OpenCV, InsightFace ArcFace, MiniFASNet, YOLO Face
7. Infrastructure Layer
   - Redis, Celery, Docker, Nginx, monitoring, storage, secrets management

## Layer Responsibilities
### Presentation Layer
- Renders dashboard, student management, camera monitoring, reports, and analytics
- Handles user sessions, role-based UI visibility, and secure API token management

### API Layer
- Exposes RESTful endpoints grouped by domain
- Applies authentication, permission checks, validation, logging, rate limiting, and standardized errors

### Service Layer
- Encapsulates business logic for registration, attendance, recognition, camera health, reports, notifications, and analytics
- Coordinates synchronous and asynchronous workflows

### Repository Layer
- Isolates persistence concerns from services
- Provides typed repositories for entities such as users, students, classes, cameras, attendance records, embeddings, and audit logs

### Database Layer
- Stores transactional and analytical data
- Supports full-text and vector similarity operations for recognition workflows

### AI Layer
- Executes image preprocessing, face detection, alignment, quality inspection, liveness detection, embedding extraction, and recognition
- Uses asynchronous queues for heavy inference workloads

### Infrastructure Layer
- Ensures containerized deployment, persistence, caching, background processing, and observability

## Dependency Direction
Dependencies move inward only:
- Presentation depends on API
- API depends on services
- Services depend on repositories
- Repositories depend on database models
- AI services may be invoked by the service layer but remain isolated behind interfaces

## Design Principles
- SOLID: each module owns a single responsibility
- DRY: common behaviors are centralized
- KISS: avoid unnecessary abstraction
- Security-first: every boundary validates identity and permissions
- Observability-first: structured logs, metrics, and traces are mandatory

## Component Map
```mermaid
flowchart TD
    A[Frontend UI] --> B[API Gateway / Routes]
    B --> C[Auth Service]
    B --> D[Academic Service]
    B --> E[Camera Service]
    B --> F[Attendance Service]
    B --> G[AI Orchestrator]
    G --> H[Detection Service]
    G --> I[Liveness Service]
    G --> J[Embedding Service]
    G --> K[Recognition Service]
    C --> L[Auth Repository]
    D --> M[Academic Repository]
    E --> N[Camera Repository]
    F --> O[Attendance Repository]
    G --> P[Vector Repository]
```
