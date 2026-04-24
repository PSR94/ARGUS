revision = "0001_initial"
down_revision = None

from alembic import op
import sqlalchemy as sa

def upgrade():
    op.create_table(
        "json_documents",
        sa.Column("id", sa.String(length=80), primary_key=True),
        sa.Column("kind", sa.String(length=60), nullable=False),
        sa.Column("name", sa.String(length=160), nullable=False),
        sa.Column("payload", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_json_documents_kind", "json_documents", ["kind"])
    op.create_index("ix_json_documents_name", "json_documents", ["name"])
    op.create_table(
        "audit_records",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("actor", sa.String(length=120), nullable=False),
        sa.Column("object_type", sa.String(length=80), nullable=False),
        sa.Column("object_id", sa.String(length=120), nullable=False),
        sa.Column("action", sa.String(length=80), nullable=False),
        sa.Column("rationale", sa.Text(), nullable=True),
        sa.Column("metadata_json", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_audit_records_created_at", "audit_records", ["created_at"])
    op.create_index("ix_audit_records_object_id", "audit_records", ["object_id"])
    op.create_index("ix_audit_records_object_type", "audit_records", ["object_type"])
    op.create_table(
        "provider_targets",
        sa.Column("id", sa.String(length=80), primary_key=True),
        sa.Column("provider", sa.String(length=60), nullable=False),
        sa.Column("model", sa.String(length=160), nullable=False),
        sa.Column("status", sa.String(length=60), nullable=False),
        sa.Column("configured", sa.Boolean(), nullable=False),
        sa.Column("secret_configured", sa.Boolean(), nullable=False),
        sa.Column("notes", sa.Text(), nullable=False),
    )
    op.create_table(
        "report_artifacts",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("run_id", sa.String(length=120), nullable=False),
        sa.Column("format", sa.String(length=20), nullable=False),
        sa.Column("path", sa.Text(), nullable=False),
        sa.Column("checksum", sa.String(length=64), nullable=False),
        sa.Column("metadata_json", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_report_artifacts_created_at", "report_artifacts", ["created_at"])
    op.create_index("ix_report_artifacts_run_id", "report_artifacts", ["run_id"])

def downgrade():
    op.drop_index("ix_report_artifacts_run_id", table_name="report_artifacts")
    op.drop_index("ix_report_artifacts_created_at", table_name="report_artifacts")
    op.drop_table("report_artifacts")
    op.drop_table("provider_targets")
    op.drop_index("ix_audit_records_object_type", table_name="audit_records")
    op.drop_index("ix_audit_records_object_id", table_name="audit_records")
    op.drop_index("ix_audit_records_created_at", table_name="audit_records")
    op.drop_table("audit_records")
    op.drop_index("ix_json_documents_name", table_name="json_documents")
    op.drop_index("ix_json_documents_kind", table_name="json_documents")
    op.drop_table("json_documents")
