revision = "001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    from sqlalchemy import text
    from alembic import op
    op.execute(text("""
        CREATE TABLE notification_log (
            id VARCHAR(36) PRIMARY KEY,
            event_type VARCHAR(100) NOT NULL,
            payload TEXT NOT NULL,
            recipient VARCHAR(255),
            content TEXT,
            created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
        )
    """))
    op.execute(text("CREATE TABLE processed_events (event_id VARCHAR(255) PRIMARY KEY)"))
    op.execute(text("CREATE INDEX ix_notification_log_event_type ON notification_log (event_type)"))


def downgrade() -> None:
    from sqlalchemy import text
    from alembic import op
    op.execute(text("DROP TABLE IF EXISTS processed_events"))
    op.execute(text("DROP TABLE IF EXISTS notification_log"))
