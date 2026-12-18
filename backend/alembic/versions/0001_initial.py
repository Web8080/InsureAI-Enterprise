"""Initial migration: creates all InsureAI tables from SQLAlchemy metadata.
Kept consistent with create_all fallback by construction (same metadata)."""
from alembic import op
from app.db import Base
from app import models  # noqa: F401

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    Base.metadata.create_all(bind=op.get_bind())

def downgrade():
    Base.metadata.drop_all(bind=op.get_bind())
