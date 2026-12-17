from alembic import op

revision = "002"
down_revision = "001"


def upgrade():
    op.execute("""ALTER TABLE broneering ADD COLUMN olek TEXT NOT NULL
        DEFAULT 'aktiivne' CHECK (olek IN ('aktiivne', 'tühistatud'))""")


def downgrade():
    op.drop_column("broneering", "olek")
