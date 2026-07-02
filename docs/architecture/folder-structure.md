# Folder Structure

## Repository Layout
```text
smart-attendance-system/
├── README.md
├── docker-compose.yml
├── Dockerfile
├── .env.example
├── .github/
│   └── workflows/
│       └── ci.yml
├── docs/
│   └── architecture/
│       ├── README.md
│       ├── software-architecture.md
│       ├── system-design.md
│       ├── folder-structure.md
│       ├── database-er-diagram.md
│       ├── api-design.md
│       ├── ai-pipeline-design.md
│       ├── deployment-architecture.md
│       ├── security-architecture.md
│       └── development-roadmap.md
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── logging.py
│   │   │   ├── exceptions.py
│   │   │   └── security.py
│   │   ├── api/
│   │   │   ├── deps.py
│   │   │   ├── v1/
│   │   │   │   ├── auth.py
│   │   │   │   ├── students.py
│   │   │   │   ├── classes.py
│   │   │   │   ├── cameras.py
│   │   │   │   ├── attendance.py
│   │   │   │   ├── reports.py
│   │   │   │   └── analytics.py
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   ├── student_service.py
│   │   │   ├── camera_service.py
│   │   │   ├── attendance_service.py
│   │   │   ├── recognition_service.py
│   │   │   ├── report_service.py
│   │   │   └── analytics_service.py
│   │   ├── repositories/
│   │   │   ├── user_repository.py
│   │   │   ├── student_repository.py
│   │   │   ├── camera_repository.py
│   │   │   ├── attendance_repository.py
│   │   │   └── embedding_repository.py
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── student.py
│   │   │   ├── class.py
│   │   │   ├── camera.py
│   │   │   ├── attendance.py
│   │   │   └── audit_log.py
│   │   ├── schemas/
│   │   │   ├── auth.py
│   │   │   ├── student.py
│   │   │   ├── camera.py
│   │   │   ├── attendance.py
│   │   │   └── report.py
│   │   ├── ai/
│   │   │   ├── detector.py
│   │   │   ├── aligner.py
│   │   │   ├── liveness.py
│   │   │   ├── embedder.py
│   │   │   ├── recognizer.py
│   │   │   └── pipeline.py
│   │   ├── workers/
│   │   │   ├── celery_app.py
│   │   │   ├── tasks.py
│   │   │   └── beat_schedule.py
│   │   └── utils/
│   │       ├── storage.py
│   │       ├── email.py
│   │       ├── notifications.py
│   │       └── reports.py
│   ├── alembic/
│   ├── tests/
│   ├── requirements.txt
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   │   ├── auth/
│   │   │   ├── dashboard/
│   │   │   ├── attendance/
│   │   │   ├── cameras/
│   │   │   ├── reports/
│   │   │   └── analytics/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── hooks/
│   │   ├── lib/
│   │   └── routes/
│   ├── package.json
│   └── vite.config.ts
├── deployment/
│   ├── nginx/
│   │   └── nginx.conf
│   ├── postgres/
│   ├── redis/
│   └── monitoring/
└── dataset/
    └── departments/
```
