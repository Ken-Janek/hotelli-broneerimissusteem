import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, event
from sqlalchemy.orm import DeclarativeBase

load_dotenv()
mootor = create_engine(os.getenv("ANDMEBAAS", "sqlite:///hotell.db"))


@event.listens_for(mootor, "connect")
def luba_viited(uhendus, _):
    uhendus.execute("PRAGMA foreign_keys=ON")


class Alus(DeclarativeBase):
    pass
