# Siin seadistame ühenduse andmebaasiga. os aitab lugeda keskkonnamuutujaid.
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, event
from sqlalchemy.orm import DeclarativeBase

# Laeme sätted failist .env. Kui ANDMEBAAS puudub, kasutame kohalikku faili hotell.db.
load_dotenv()
mootor = create_engine(os.getenv("ANDMEBAAS", "sqlite:///hotell.db"))


# Dekoraator @event.listens_for kutsub alloleva funktsiooni välja iga uue ühenduse loomisel.
@event.listens_for(mootor, "connect")
def luba_viited(uhendus, _):
    # SQLite peab kontrollima, et broneering viitaks olemasolevale toale.
    # Alakriips tähistab teist argumenti, mida me siin ei kasuta.
    uhendus.execute("PRAGMA foreign_keys=ON")


# Tuba ja Broneering pärivad selle klassi kaudu SQLAlchemy oskuse siduda klass tabeliga.
# pass jätab klassi tühjaks, sest kõik vajalik tuleb juba DeclarativeBase’ist.
class Alus(DeclarativeBase):
    pass
