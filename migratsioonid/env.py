from alembic import context
from baas import mootor

with mootor.connect() as uhendus:
    context.configure(connection=uhendus)
    with context.begin_transaction():
        context.run_migrations()
