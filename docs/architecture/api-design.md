# API Design

## API Versioning
All APIs are versioned under /api/v1/.

## Authentication
- JWT-based authentication with refresh tokens
- Role-based and permission-based access control
- Secure password handling with bcrypt
- Token expiration and rotation policies

## Core Endpoints
### Authentication
- POST /api/v1/auth/login
- POST /api/v1/auth/refresh
- POST /api/v1/auth/logout
- GET /api/v1/auth/me

### Users and Roles
- GET /api/v1/users
- POST /api/v1/users
- GET /api/v1/users/{id}
- PATCH /api/v1/users/{id}
- DELETE /api/v1/users/{id}
- GET /api/v1/roles

### Academic Management
- GET /api/v1/departments
- POST /api/v1/departments
- GET /api/v1/programs
- GET /api/v1/classes
- POST /api/v1/classes
- GET /api/v1/sessions
- POST /api/v1/sessions
- GET /api/v1/students
- POST /api/v1/students
- PATCH /api/v1/students/{id}

### Camera Management
- GET /api/v1/cameras
- POST /api/v1/cameras
- PATCH /api/v1/cameras/{id}
- GET /api/v1/cameras/{id}/health
- POST /api/v1/cameras/{id}/reconnect

### Dataset Collection
- POST /api/v1/datasets/{student_id}/capture
- POST /api/v1/datasets/{student_id}/upload
- GET /api/v1/datasets/{student_id}
- POST /api/v1/datasets/{student_id}/quality-check

### AI and Recognition
- POST /api/v1/recognition/process-frame
- POST /api/v1/recognition/verify
- GET /api/v1/recognition/health
- POST /api/v1/recognition/rebuild-embeddings

### Attendance
- GET /api/v1/attendance/sessions/{session_id}
- POST /api/v1/attendance/mark-present
- PATCH /api/v1/attendance/{id}
- GET /api/v1/attendance/summary
- GET /api/v1/attendance/breaks

### Reports and Analytics
- GET /api/v1/reports/daily
- GET /api/v1/reports/weekly
- GET /api/v1/reports/monthly
- GET /api/v1/reports/semester
- GET /api/v1/analytics/dashboard
- GET /api/v1/analytics/accuracy

## Response Standards
- Consistent envelope with success, data, and metadata
- Standard HTTP status codes
- Centralized error handling with machine-readable codes
- Pagination and filters for list endpoints

## Request/Response Model
```json
{
  "success": true,
  "data": {},
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 120
  }
}
```

## Security Controls
- Rate limiting per IP and per authenticated user
- CSRF protection for cookie-based sessions if ever enabled
- Secure headers on all responses
- Audited mutation endpoints
