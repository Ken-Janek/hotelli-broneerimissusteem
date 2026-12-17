from alembic import op

revision = "003"
down_revision = "002"


def upgrade():
    op.execute("""ALTER TABLE tuba ADD COLUMN oohind INTEGER NOT NULL
        DEFAULT 6000 CHECK (oohind > 0)""")
    op.execute("UPDATE tuba SET oohind = 9000 WHERE number = '201'")


def downgrade():
    op.drop_column("tuba", "oohind")
