from datetime import date

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from baas import mootor
from teenus import broneeri, broneeringu_hind, tuhista_broneering


def kuupaev(kusimus):
    try:
        return date.fromisoformat(input(kusimus))
    except ValueError:
        raise ValueError("Kasuta kuupäeva kujul AAAA-KK-PP.") from None


def tegevus(valik):
    if valik == "1":
        number = input("Tuba (101, 102 või 201): ").strip()
        klient = input("Kliendi nimi: ")
        algus = kuupaev("Saabumine (AAAA-KK-PP): ")
        lopp = kuupaev("Lahkumine (AAAA-KK-PP): ")
    elif valik in ("2", "3"):
        tunnus = input("Broneeringu number: ").strip()
        if not tunnus.isdecimal() or len(tunnus) > 18:
            raise ValueError("Sisesta broneeringu number.")
        tunnus = int(tunnus)
    else:
        raise ValueError("Vali 0, 1, 2 või 3.")

    with Session(mootor) as seanss, seanss.begin():
        if valik in ("1", "2"):
            # Lukusta enne lugemist, et teine kirjutaja ei saaks sama aega võtta.
            seanss.execute(text("BEGIN IMMEDIATE"))
        if valik == "1":
            tunnus = broneeri(seanss, number, klient, algus, lopp)
            return f"Broneering loodud. Number {tunnus}."
        if valik == "2":
            tuhista_broneering(seanss, tunnus)
            return "Broneering tühistatud."
        eurod, sendid = divmod(broneeringu_hind(seanss, tunnus), 100)
        return f"Hind kokku {eurod},{sendid:02d} €."


if __name__ == "__main__":
    while True:
        print("\n1  Broneeri tuba    2  Tühista    3  Arvuta hind    0  Välju")
        valik = input("Valik: ").strip()
        if valik == "0":
            break
        try:
            print(tegevus(valik))
        except ValueError as viga:
            print(viga)
        except SQLAlchemyError:
            print("Andmebaasi viga. Kontrolli migratsioone ja proovi uuesti.")
