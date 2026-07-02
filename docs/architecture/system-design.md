# System Design

## Overview
The system is designed for a university or enterprise classroom environment where multiple cameras and local or remote inference workers process live video streams and update attendance and analytics in near real time.

## Runtime Topology
### Core Services
- API Service: handles user requests and orchestrates domain operations
- Worker Service: processes image inference jobs, recognition tasks, report generation, and notifications
- Scheduler Service: triggers periodic jobs such as daily attendance closeouts, missing student checks, and analytics recalculation
- Cache Service: Redis for short-lived state, rate limiting counters, and job coordination
- Database Service: PostgreSQL for transactional data and vector storage
- Web Server: Nginx as a reverse proxy and TLS termination point

## Request Flow
1. User authenticates through the frontend
2. Frontend sends a request to FastAPI
3. FastAPI validates input and calls the appropriate service
4. Services interact with repositories and AI components
5. Background jobs process heavy inference workloads asynchronously
6. Results are persisted and reflected in the dashboard in real time

## Event and Workflow Design
- Camera frame ingestion triggers detection and recognition jobs
- Recognition results generate attendance events and dashboard state
- Absence policies and break monitoring run on scheduled intervals
- Notification events are emitted for abnormal states

## Scalability Strategy
- Horizontal scaling for API instances behind Nginx
- Multiple Celery workers for inference and analytics jobs
- Stateless API services with shared PostgreSQL/Redis backends
- Separate queues for recognition, reporting, and notification workloads

## Observability
- Structured JSON logging across all services
- Prometheus-compatible metrics and health endpoints
- Centralized log aggregation and alerting
- Health checks for API, database, Redis, and camera endpoints

## Performance Targets
- Authentication and dashboard requests: under 300 ms p95 in normal load
- Face recognition inference: optimized for near real-time classroom monitoring
- Attendance updates: low latency with asynchronous queueing for imaging workloads

## Resilience Design
- Retry policies for transient AI inference and queue failures
- Dead-letter queues for invalid or unrecoverable tasks
- Automatic reconnect handling for RTSP and IP camera streams
- Idempotent processing for attendance and recognition events
