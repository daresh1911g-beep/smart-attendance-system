"""initial

Revision ID: 0001_initial
Revises: 
Create Date: 2026-07-02 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

revision = '0001_initial'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # enable required extensions
    op.execute("CREATE EXTENSION IF NOT EXISTS pgcrypto;")
    op.execute("CREATE EXTENSION IF NOT EXISTS vector;")

    # Core identity tables
    op.create_table(
        'roles',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('name', sa.String(length=128), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default=sa.text('true')),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1'),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('deleted_at', sa.TIMESTAMP(timezone=True), nullable=True),
        sa.Column('created_by', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('updated_by', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.UniqueConstraint('name', name='uq_role_name'),
    )

    op.create_table(
        'permissions',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('name', sa.String(length=128), nullable=False),
        sa.Column('action', sa.String(length=64), nullable=False),
        sa.Column('resource', sa.String(length=128), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default=sa.text('true')),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1'),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('deleted_at', sa.TIMESTAMP(timezone=True), nullable=True),
        sa.Column('created_by', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('updated_by', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.UniqueConstraint('name', name='uq_permission_name'),
    )

    op.create_table(
        'users',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('email', sa.String(length=255), nullable=False),
        sa.Column('full_name', sa.String(length=255), nullable=True),
        sa.Column('phone_number', sa.String(length=32), nullable=True),
        sa.Column('is_staff', sa.Boolean(), nullable=False, server_default=sa.text('false')),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default=sa.text('true')),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1'),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('deleted_at', sa.TIMESTAMP(timezone=True), nullable=True),
        sa.Column('created_by', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('updated_by', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.UniqueConstraint('email', name='uq_user_email'),
        sa.UniqueConstraint('phone_number', name='uq_user_phone'),
    )

    op.create_table(
        'identities',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('user_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('provider', sa.String(length=64), nullable=False),
        sa.Column('provider_id', sa.String(length=255), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default=sa.text('true')),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1'),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.UniqueConstraint('provider', 'provider_id', name='uq_identity_provider_provider_id'),
    )
    op.create_index('ix_identities_user_id', 'identities', ['user_id'])

    # Departments, Courses, Subjects
    op.create_table(
        'departments',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('name', sa.String(length=128), nullable=False),
        sa.Column('code', sa.String(length=32), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default=sa.text('true')),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1'),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.UniqueConstraint('name', name='uq_department_name'),
        sa.UniqueConstraint('code', name='uq_department_code'),
    )

    op.create_table(
        'courses',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('department_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('code', sa.String(length=64), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('credit_hours', sa.Integer(), nullable=False, server_default='3'),
        sa.UniqueConstraint('code', name='uq_course_code'),
    )

    op.create_table(
        'subjects',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('course_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('code', sa.String(length=64), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.UniqueConstraint('course_id', 'code', name='uq_subject_course_code'),
    )

    # Classrooms, Seats
    op.create_table(
        'classrooms',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('name', sa.String(length=128), nullable=False),
        sa.Column('capacity', sa.Integer(), nullable=False),
        sa.Column('location', sa.String(length=255), nullable=True),
        sa.Column('description', sa.Text(), nullable=True),
        sa.UniqueConstraint('name', name='uq_classroom_name'),
    )

    op.create_table(
        'seats',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('classroom_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('row_label', sa.String(length=16), nullable=False),
        sa.Column('column_label', sa.String(length=16), nullable=False),
        sa.Column('seat_number', sa.Integer(), nullable=False),
        sa.UniqueConstraint('classroom_id', 'row_label', 'column_label', name='uq_seat_location'),
    )

    # Teachers, Students
    op.create_table(
        'teachers',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('user_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('department_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('employee_number', sa.String(length=64), nullable=False),
        sa.Column('qualification', sa.String(length=128), nullable=True),
        sa.Column('bio', sa.Text(), nullable=True),
        sa.UniqueConstraint('employee_number', name='uq_teacher_employee_number'),
    )

    op.create_table(
        'students',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('user_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('student_number', sa.String(length=64), nullable=False),
        sa.Column('enrollment_date', sa.TIMESTAMP(timezone=True), nullable=False),
        sa.Column('major', sa.String(length=128), nullable=True),
        sa.Column('grade_level', sa.String(length=64), nullable=True),
        sa.UniqueConstraint('student_number', name='uq_student_number'),
    )

    # Academic classes, timetables, enrollments
    op.create_table(
        'classes',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('course_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('subject_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('classroom_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('teacher_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('name', sa.String(length=128), nullable=False),
        sa.Column('schedule_start', sa.TIMESTAMP(timezone=True), nullable=True),
        sa.Column('schedule_end', sa.TIMESTAMP(timezone=True), nullable=True),
        sa.Column('capacity', sa.Integer(), nullable=False, server_default='30'),
        sa.UniqueConstraint('course_id', 'subject_id', 'name', name='uq_class_course_subject_name'),
    )

    op.create_table(
        'timetables',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('academic_class_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('day_of_week', sa.Integer(), nullable=False),
        sa.Column('start_time', sa.String(length=10), nullable=False),
        sa.Column('end_time', sa.String(length=10), nullable=False),
        sa.Column('location', sa.String(length=255), nullable=True),
        sa.UniqueConstraint('academic_class_id', 'day_of_week', 'start_time', name='uq_timetable_slot'),
    )

    op.create_table(
        'student_enrollments',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('student_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('academic_class_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('enrollment_date', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('status', sa.String(length=64), nullable=False, server_default='active'),
        sa.UniqueConstraint('student_id', 'academic_class_id', name='uq_student_enrollment'),
    )

    # Attendance
    op.create_table(
        'attendance',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('academic_class_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('period_name', sa.String(length=128), nullable=False),
        sa.Column('start_date', sa.TIMESTAMP(timezone=True), nullable=False),
        sa.Column('end_date', sa.TIMESTAMP(timezone=True), nullable=True),
        sa.Column('status', sa.String(length=64), nullable=False, server_default='draft'),
        sa.UniqueConstraint('academic_class_id', 'period_name', name='uq_attendance_class_period'),
    )

    op.create_table(
        'attendance_sessions',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('attendance_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('academic_class_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('session_date', sa.TIMESTAMP(timezone=True), nullable=False),
        sa.Column('start_time', sa.String(length=10), nullable=False),
        sa.Column('end_time', sa.String(length=10), nullable=False),
        sa.Column('location', sa.String(length=255), nullable=True),
        sa.UniqueConstraint('attendance_id', 'session_date', name='uq_attendance_session_date'),
    )

    op.create_table(
        'attendance_records',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('session_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('academic_class_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('student_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('status', sa.String(length=64), nullable=False),
        sa.Column('remarks', sa.String(length=512), nullable=True),
        sa.Column('recorded_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.UniqueConstraint('session_id', 'student_id', name='uq_attendance_record_session_student'),
    )

    # Biometric and recognition
    op.create_table(
        'face_profiles',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('user_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('name', sa.String(length=128), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('is_primary', sa.Boolean(), nullable=False, server_default=sa.text('false')),
        sa.UniqueConstraint('user_id', 'name', name='uq_face_profile_user_name'),
    )

    op.create_table(
        'face_embeddings',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('profile_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('embedding', sa.dialects.postgresql.ARRAY(sa.Float), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
    )

    # We'll replace the above generic array with pgvector column via raw SQL to ensure vector type and indexes
    op.execute("ALTER TABLE face_embeddings DROP COLUMN embedding;")
    op.execute("ALTER TABLE face_embeddings ADD COLUMN embedding vector(512) NOT NULL;")

    # Recognition logs
    op.create_table(
        'recognition_logs',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('face_profile_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('camera_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('detected_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('similarity_score', sa.Float(), nullable=False),
        sa.Column('notes', sa.String(length=512), nullable=True),
    )

    # Cameras and assignments
    op.create_table(
        'cameras',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('name', sa.String(length=128), nullable=False),
        sa.Column('model', sa.String(length=128), nullable=True),
        sa.Column('location', sa.String(length=255), nullable=True),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('stream_url', sa.String(length=512), nullable=True),
        sa.UniqueConstraint('name', name='uq_camera_name'),
    )

    op.create_table(
        'camera_assignments',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('camera_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('classroom_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('active', sa.Boolean(), nullable=False, server_default=sa.text('true')),
        sa.UniqueConstraint('camera_id', 'classroom_id', name='uq_camera_assignment'),
    )

    op.create_table(
        'seat_assignments',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('seat_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('student_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('academic_class_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('assigned_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.UniqueConstraint('seat_id', 'academic_class_id', name='uq_seat_assignment'),
    )

    # Notifications, audit logs, system settings
    op.create_table(
        'notifications',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('recipient_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('message', sa.Text(), nullable=False),
        sa.Column('channel', sa.String(length=64), nullable=False, server_default='email'),
        sa.Column('priority', sa.String(length=32), nullable=False, server_default='normal'),
        sa.Column('is_read', sa.Boolean(), nullable=False, server_default=sa.text('false')),
        sa.Column('sent_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.UniqueConstraint('recipient_id', 'title', name='uq_notification_recipient_title'),
    )

    op.create_table(
        'audit_logs',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('event_type', sa.String(length=128), nullable=False),
        sa.Column('actor_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('target_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('details', sa.JSON(), nullable=True),
        sa.Column('occurred_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
    )

    op.create_table(
        'system_settings',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('key', sa.String(length=128), nullable=False),
        sa.Column('value', sa.JSON(), nullable=False),
        sa.Column('description', sa.String(length=255), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default=sa.text('true')),
        sa.UniqueConstraint('key', name='uq_system_setting_key'),
    )

    # Association tables
    op.create_table(
        'user_roles',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('user_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('role_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.UniqueConstraint('user_id', 'role_id', name='uq_user_role'),
    )

    op.create_table(
        'role_permissions',
        sa.Column('id', sa.dialects.postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('role_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('permission_id', sa.dialects.postgresql.UUID(as_uuid=True), nullable=False),
        sa.UniqueConstraint('role_id', 'permission_id', name='uq_role_permission'),
    )

    # Indexes
    op.create_index('ix_users_email', 'users', ['email'], unique=True)
    op.create_index('ix_users_phone', 'users', ['phone_number'], unique=True)
    op.create_index('ix_roles_name', 'roles', ['name'], unique=True)
    op.create_index('ix_permissions_name', 'permissions', ['name'], unique=True)

    op.create_index('ix_courses_code', 'courses', ['code'], unique=True)
    op.create_index('ix_departments_code', 'departments', ['code'], unique=True)

    op.create_index('ix_face_embeddings_profile_id', 'face_embeddings', ['profile_id'])

    # Create vector indexes for efficient similarity search
    op.execute("CREATE INDEX IF NOT EXISTS face_embeddings_embedding_ivfflat_idx ON face_embeddings USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);")
    op.execute("CREATE INDEX IF NOT EXISTS face_embeddings_embedding_hnsw_idx ON face_embeddings USING hnsw (embedding vector_cosine_ops) WITH (m=16, ef_construction=200);")


def downgrade() -> None:
    # drop indexes
    op.execute("DROP INDEX IF EXISTS face_embeddings_embedding_hnsw_idx;")
    op.execute("DROP INDEX IF EXISTS face_embeddings_embedding_ivfflat_idx;")

    op.drop_index('ix_face_embeddings_profile_id', table_name='face_embeddings')
    op.drop_index('ix_departments_code', table_name='departments')
    op.drop_index('ix_courses_code', table_name='courses')
    op.drop_index('ix_permissions_name', table_name='permissions')
    op.drop_index('ix_roles_name', table_name='roles')
    op.drop_index('ix_users_phone', table_name='users')
    op.drop_index('ix_users_email', table_name='users')

    # drop association tables
    op.drop_table('role_permissions')
    op.drop_table('user_roles')

    # drop settings, audit, notifications
    op.drop_table('system_settings')
    op.drop_table('audit_logs')
    op.drop_table('notifications')

    # drop seat assignments, camera assignments, cameras
    op.drop_table('seat_assignments')
    op.drop_table('camera_assignments')
    op.drop_table('cameras')

    # drop recognition, face embeddings, face profiles
    op.drop_table('recognition_logs')
    op.execute("DROP TABLE IF EXISTS face_embeddings;")
    op.drop_table('face_profiles')

    # drop attendance related
    op.drop_table('attendance_records')
    op.drop_table('attendance_sessions')
    op.drop_table('attendance')

    # drop enrollments, timetables, classes
    op.drop_table('student_enrollments')
    op.drop_table('timetables')
    op.drop_table('classes')

    # drop students, teachers
    op.drop_table('students')
    op.drop_table('teachers')

    # drop seats, classrooms
    op.drop_table('seats')
    op.drop_table('classrooms')

    # drop subjects, courses, departments
    op.drop_table('subjects')
    op.drop_table('courses')
    op.drop_table('departments')

    # identities and users
    op.drop_table('identities')
    op.drop_table('users')

    # permissions, roles, associations
    op.drop_table('permissions')
    op.drop_table('roles')

    # drop extensions
    op.execute("DROP EXTENSION IF EXISTS vector;")
    op.execute("DROP EXTENSION IF EXISTS pgcrypto;")
