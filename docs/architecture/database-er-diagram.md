# Database ER Diagram

## Core Design Goals
- UUID primary keys for all entities
- Strong foreign key integrity
- Soft delete support for student, camera, and attendance-related records
- Timestamped audit fields for traceability
- pgvector support for face embeddings
- Indexed relationships for high-throughput lookup

## ER Diagram
```mermaid
erDiagram
    USERS ||--o{ USER_ROLES : has
    USERS ||--o{ AUDIT_LOGS : creates
    DEPARTMENTS ||--o{ PROGRAMS : contains
    PROGRAMS ||--o{ BATCHES : has
    BATCHES ||--o{ CLASSES : has
    CLASSES ||--o{ SESSIONS : has
    SESSIONS ||--o{ STUDENTS : includes
    STUDENTS ||--o{ FACE_DATASETS : has
    STUDENTS ||--o{ ATTENDANCE_RECORDS : has
    CAMERAS ||--o{ ATTENDANCE_RECORDS : observes
    ATTENDANCE_RECORDS ||--o{ ATTENDANCE_EVENTS : includes
    STUDENTS ||--o{ NOTIFICATIONS : receives

    USERS {
      uuid id PK
      string email
      string password_hash
      string full_name
      boolean is_active
      boolean is_deleted
      timestamp created_at
      timestamp updated_at
    }

    USER_ROLES {
      uuid id PK
      uuid user_id FK
      string role
    }

    DEPARTMENTS {
      uuid id PK
      string name
      string code
      boolean is_deleted
    }

    PROGRAMS {
      uuid id PK
      uuid department_id FK
      string name
    }

    BATCHES {
      uuid id PK
      uuid program_id FK
      string batch_name
    }

    CLASSES {
      uuid id PK
      uuid batch_id FK
      string section
      string semester
      string academic_year
    }

    SESSIONS {
      uuid id PK
      uuid class_id FK
      string session_name
      timestamp start_time
      timestamp end_time
    }

    STUDENTS {
      uuid id PK
      uuid session_id FK
      string roll_number
      string full_name
      string department_code
      string year
      string semester
      string section
      boolean is_active
      boolean is_deleted
    }

    FACE_DATASETS {
      uuid id PK
      uuid student_id FK
      string dataset_path
      int image_count
      float quality_score
      boolean is_verified
      timestamp created_at
    }

    FACE_EMBEDDINGS {
      uuid id PK
      uuid student_id FK
      vector embedding
      string model_version
      timestamp created_at
    }

    CAMERAS {
      uuid id PK
      string name
      string source_type
      string rtsp_url
      string location
      boolean is_active
      boolean is_deleted
    }

    ATTENDANCE_RECORDS {
      uuid id PK
      uuid student_id FK
      uuid camera_id FK
      uuid session_id FK
      string status
      timestamp check_in_time
      timestamp check_out_time
      int break_minutes
      boolean is_missing
      boolean is_absent
      boolean is_deleted
    }

    ATTENDANCE_EVENTS {
      uuid id PK
      uuid attendance_id FK
      string event_type
      timestamp event_time
      string details
    }

    AUDIT_LOGS {
      uuid id PK
      uuid actor_id FK
      string action
      string entity_type
      uuid entity_id
      json payload
      timestamp created_at
    }
```

## Table Conventions
- All tables use UUID as primary keys
- Common audit columns: created_at, updated_at, deleted_at, created_by, updated_by
- Soft delete is implemented with is_deleted and deleted_at
- Face vectors are stored in pgvector for similarity search

## Indexing Strategy
- Indexes on foreign keys and frequently queried columns
- Composite indexes on student_id + session_id + status for attendance queries
- Vector index using pgvector for embedding similarity search
- Partial indexes for active and non-deleted records
