# ORM seob Pythoni objektid andmebaasi ridadega. date tähistab kuupäeva ilma kellaajata.
from datetime import date
from sqlalchemy import ForeignKey, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column
from baas import Alus


# Üks Tuba objekt vastab ühele reale tabelis tuba.
class Tuba(Alus):
    __tablename__ = "tuba"
    # Mapped[int] näitab täisarvulist veergu. Primaarvõti id eristab tabeli ridu.
    id: Mapped[int] = mapped_column(primary_key=True)
    # Külaline kasutab toa numbrit, näiteks 101. unique=True keelab sama numbri kordamise.
    number: Mapped[str] = mapped_column(unique=True)
    # Hoiame hinda täissentides. Näiteks 6000 tähendab 60 eurot.
    oohind: Mapped[int]


class Broneering(Alus):
    __tablename__ = "broneering"
    # Andmebaas kontrollib kuupäevade järjekorda ka otse tabelisse kirjutamisel.
    __table_args__ = (CheckConstraint("lopp > algus"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    # Välisvõti seob broneeringu toaga. Ühel toal võib eri aegadel olla mitu broneeringut.
    # Indeks aitab andmebaasil kiiresti leida just selle toa broneeringud.
    tuba_id: Mapped[int] = mapped_column(ForeignKey("tuba.id"), index=True)
    klient: Mapped[str]
    algus: Mapped[date]
    lopp: Mapped[date]
    # Kui me loomisel olekut ei anna, kasutab SQLAlchemy väärtust „aktiivne“.
    olek: Mapped[str] = mapped_column(default="aktiivne")

