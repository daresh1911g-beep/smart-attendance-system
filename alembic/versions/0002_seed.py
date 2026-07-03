"""seed_data

Revision ID: 0002_seed
Revises: 0001_initial
Create Date: 2026-07-02 00:10:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column
from sqlalchemy import String, JSON

revision = '0002_seed'
down_revision = '0001_initial'
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Insert default roles
    op.execute("INSERT INTO roles (id, name, description, created_at) VALUES (gen_random_uuid(), 'admin', 'Administrator role', now());")
    op.execute("INSERT INTO roles (id, name, description, created_at) VALUES (gen_random_uuid(), 'teacher', 'Teacher role', now());")
    op.execute("INSERT INTO roles (id, name, description, created_at) VALUES (gen_random_uuid(), 'student', 'Student role', now());")

    # Insert sample departments
    op.execute("INSERT INTO departments (id, name, code, created_at) VALUES (gen_random_uuid(), 'Computer Science', 'CS', now());")
    op.execute("INSERT INTO departments (id, name, code, created_at) VALUES (gen_random_uuid(), 'Mathematics', 'MATH', now());")

    # Insert sample courses and subjects
    op.execute("INSERT INTO courses (id, department_id, code, title, created_at) VALUES (gen_random_uuid(), (SELECT id FROM departments WHERE code='CS' LIMIT 1), 'CS101', 'Intro to Computer Science', now());")
    op.execute("INSERT INTO subjects (id, course_id, code, title, created_at) VALUES (gen_random_uuid(), (SELECT id FROM courses WHERE code='CS101' LIMIT 1), 'CS101-1', 'Programming Basics', now());")

    # Add basic system settings
    op.execute("INSERT INTO system_settings (id, key, value, description, created_at) VALUES (gen_random_uuid(), 'site.name', '{"value": "Smart Attendance"}', 'Application display name', now());")


def downgrade() -> None:
    op.execute("DELETE FROM system_settings WHERE key='site.name';")
    op.execute("DELETE FROM subjects WHERE code='CS101-1';")
    op.execute("DELETE FROM courses WHERE code='CS101';")
    op.execute("DELETE FROM departments WHERE code IN ('CS','MATH');")
    op.execute("DELETE FROM roles WHERE name IN ('admin','teacher','student');")
