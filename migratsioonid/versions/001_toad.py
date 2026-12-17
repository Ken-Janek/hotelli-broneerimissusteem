from alembic import op

revision = "001"
down_revision = None


def upgrade():
    op.execute("CREATE TABLE tuba (id INTEGER PRIMARY KEY, number TEXT NOT NULL UNIQUE)")
    op.execute("""CREATE TABLE broneering (
        id INTEGER PRIMARY KEY, tuba_id INTEGER NOT NULL REFERENCES tuba(id),
        klient TEXT NOT NULL, algus DATE NOT NULL, lopp DATE NOT NULL,
        CHECK (lopp > algus))""")
    op.create_index("ix_broneering_tuba_id", "broneering", ["tuba_id"])
    op.execute("INSERT INTO tuba(number) VALUES ('101'), ('102'), ('201')")


def downgrade():
    op.drop_table("broneering")
    op.drop_table("tuba")
