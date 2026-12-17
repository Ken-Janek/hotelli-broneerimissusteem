# Alembicu op pakub käske andmebaasi struktuuri muutmiseks.
from alembic import op

# revision on selle muudatuse tunnus. None tähendab, et varasemat versiooni pole.
revision = "001"
down_revision = None


# upgrade viib andmebaasi edasi. Esimene samm loob toad ja seejärel broneeringud.
def upgrade():
    op.execute("CREATE TABLE tuba (id INTEGER PRIMARY KEY, number TEXT NOT NULL UNIQUE)")
    # REFERENCES seob kirje toaga. NOT NULL nõuab väärtust ja CHECK kontrollib kuupäevi.
    op.execute("""CREATE TABLE broneering (
        id INTEGER PRIMARY KEY, tuba_id INTEGER NOT NULL REFERENCES tuba(id),
        klient TEXT NOT NULL, algus DATE NOT NULL, lopp DATE NOT NULL,
        CHECK (lopp > algus))""")
    op.create_index("ix_broneering_tuba_id", "broneering", ["tuba_id"])
    # Lisame kolm tuba, et kohe pärast paigaldamist saaks broneeringuid teha.
    op.execute("INSERT INTO tuba(number) VALUES ('101'), ('102'), ('201')")


# downgrade võtab muudatuse tagasi. Kustutame esmalt tubadele viitava tabeli.
# Tabelite eemaldamisel kaovad ka nende andmed.
def downgrade():
    op.drop_table("broneering")
    op.drop_table("tuba")
