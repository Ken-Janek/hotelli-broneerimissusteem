# Alembic kasutab seda faili, et muuta rakendusega sama andmebaasi.
from alembic import context
from baas import mootor

# with avab ühenduse ja sulgeb selle pärast töö lõppu.
with mootor.connect() as uhendus:
    context.configure(connection=uhendus)
    # Alembic kontrollib andmebaasi versiooni ja käivitab vajalikud migratsioonid järjekorras.
    with context.begin_transaction():
        context.run_migrations()
