from alembic import op

# Alembic rakendab selle hinnamuudatuse pärast versiooni 002.
revision = "003"
down_revision = "002"


def upgrade():
    # Kõik toad saavad algul ööhinnaks 6000 senti. CHECK nõuab positiivset hinda.
    op.execute("""ALTER TABLE tuba ADD COLUMN oohind INTEGER NOT NULL
        DEFAULT 6000 CHECK (oohind > 0)""")
    # WHERE piirab hinnamuutuse toaga 201. Selle toa öö maksab 90 eurot.
    op.execute("UPDATE tuba SET oohind = 9000 WHERE number = '201'")


def downgrade():
    # Versioonile 002 naastes eemaldame ööhinna veeru koos hindadega.
    op.drop_column("tuba", "oohind")
