from datetime import date
from sqlalchemy import ForeignKey, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column
from baas import Alus


class Tuba(Alus):
    __tablename__ = "tuba"
    id: Mapped[int] = mapped_column(primary_key=True)
    number: Mapped[str] = mapped_column(unique=True)
    oohind: Mapped[int]


class Broneering(Alus):
    __tablename__ = "broneering"
    __table_args__ = (CheckConstraint("lopp > algus"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    tuba_id: Mapped[int] = mapped_column(ForeignKey("tuba.id"), index=True)
    klient: Mapped[str]
    algus: Mapped[date]
    lopp: Mapped[date]
    olek: Mapped[str] = mapped_column(default="aktiivne")

