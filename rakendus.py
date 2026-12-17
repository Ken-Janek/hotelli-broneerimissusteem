# Alusta lugemist faili lõpus olevast menüüst. Sealt jõuad funktsiooni tegevus.
from datetime import date

# Session vahendab andmebaasitoiminguid. text võimaldab käivitada SQL-i otse.
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

# Impordime oma failidest andmebaasi mootori ja kolm menüüst käivitatavat toimingut.
from baas import mootor
from teenus import broneeri, broneeringu_hind, tuhista_broneering


def kuupaev(kusimus):
    try:
        # input annab teksti. fromisoformat muudab selle kuupäevaks, millega saab arvutada.
        return date.fromisoformat(input(kusimus))
    except ValueError:
        # from None jätab algse tehnilise veateate kasutajale näidatavast veast välja.
        raise ValueError("Kasuta kuupäeva kujul AAAA-KK-PP.") from None


def tegevus(valik):
    # input tagastab teksti, seega võrdleme valikut jutumärkides numbriga.
    if valik == "1":
        number = input("Tuba (101, 102 või 201): ").strip()
        klient = input("Kliendi nimi: ")
        algus = kuupaev("Saabumine (AAAA-KK-PP): ")
        lopp = kuupaev("Lahkumine (AAAA-KK-PP): ")
    # Tühistamiseks ja hinna leidmiseks piisab broneeringu numbrist.
    elif valik in ("2", "3"):
        tunnus = input("Broneeringu number: ").strip()
        if not tunnus.isdecimal() or len(tunnus) > 18:
            raise ValueError("Sisesta broneeringu number.")
        # Pärast numbrite kontrolli teisendame teksti täisarvuks.
        tunnus = int(tunnus)
    else:
        raise ValueError("Vali 0, 1, 2 või 3.")

    # with sulgeb seansi automaatselt. Tehing seob muudatused üheks tervikuks.
    # Edu korral kinnitatakse need koos, vea korral võetakse tagasi.
    with Session(mootor) as seanss, seanss.begin():
        if valik in ("1", "2"):
            # Lukusta enne lugemist, et teine kirjutaja ei saaks sama aega võtta.
            seanss.execute(text("BEGIN IMMEDIATE"))
        # return lõpetab funktsiooni ja annab menüüle kuvamiseks teksti.
        if valik == "1":
            tunnus = broneeri(seanss, number, klient, algus, lopp)
            return f"Broneering loodud. Number {tunnus}."
        if valik == "2":
            tuhista_broneering(seanss, tunnus)
            return "Broneering tühistatud."
        # Valik 3. divmod jagab summa sajaga ning annab jagatise ja jäägi.
        # Näiteks 6005 senti annab 60 eurot ja 5 senti. Vorming 02d kuvab 5 kujul 05.
        eurod, sendid = divmod(broneeringu_hind(seanss, tunnus), 100)
        return f"Hind kokku {eurod},{sendid:02d} €."


# Menüü käivitub ainult selle faili otse käivitamisel.
if __name__ == "__main__":
    # Tsükkel kordab menüüd seni, kuni kasutaja valib 0 ja break lõpetab tsükli.
    while True:
        print("\n1  Broneeri tuba    2  Tühista    3  Arvuta hind    0  Välju")
        valik = input("Valik: ").strip()
        if valik == "0":
            break
        # try ja except lubavad pärast sisestus- või andmebaasiviga menüüsse tagasi tulla.
        try:
            print(tegevus(valik))
        except ValueError as viga:
            print(viga)
        except SQLAlchemyError:
            print("Andmebaasi viga. Kontrolli migratsioone ja proovi uuesti.")
