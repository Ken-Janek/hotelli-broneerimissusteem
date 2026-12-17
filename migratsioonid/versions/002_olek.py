from alembic import op

# See samm eeldab, et versioon 001 on tabelid juba loonud.
revision = "002"
down_revision = "001"


def upgrade():
    # ALTER TABLE lisab olemasolevale tabelile veeru. Senised kirjed saavad vaikeoleku
    # „aktiivne“. CHECK lubab salvestada ainult kaks allpool loetletud olekut.
    op.execute("""ALTER TABLE broneering ADD COLUMN olek TEXT NOT NULL
        DEFAULT 'aktiivne' CHECK (olek IN ('aktiivne', 'tühistatud'))""")


def downgrade():
    # Tagasipööramisel kaob koos veeruga ka info selle kohta, millised broneeringud tühistati.
    op.drop_column("broneering", "olek")
