# Siin on hotelli reeglid. Neid saab testida ilma menüü ja andmebaasita.
from datetime import date


# Anname funktsioonile kaasa kella. Tavaliselt annab date.today tänase kuupäeva,
# testis saame selle asendada kindlat kuupäeva tagastava funktsiooniga.
def kontrolli(algus, lopp, ajad, kell=date.today):
    if algus < kell():
        # raise katkestab funktsiooni. Menüü püüab vea kinni ja näitab seda kasutajale.
        raise ValueError("Saabumine on minevikus.")
    if lopp <= algus:
        raise ValueError("Lahkumine peab olema pärast saabumist.")
    # Iga paar sisaldab ühe aktiivse broneeringu saabumis- ja lahkumispäeva.
    for saabumine, lahkumine in ajad:
        # Ajad kattuvad, kui kumbki külastus algab enne teise lõppu.
        # Kasutame märki <, sest lahkumispäeval võib järgmine külaline saabuda.
        if algus < lahkumine and saabumine < lopp:
            raise ValueError("Tuba on hõivatud.")


def tuhista(olek):
    # Märk != tähendab „ei võrdu“. Ainult aktiivse broneeringu saab tühistada.
    if olek != "aktiivne":
        raise ValueError("Broneering on juba tühistatud.")
    # Tagastame uue oleku. Selle salvestamise eest hoolitseb teenus.py.
    return "tühistatud"


def hind(algus, lopp, oohind):
    if lopp <= algus:
        raise ValueError("Vaja on vähemalt üht ööd.")
    # Kuupäevade vahe on ajavahemik. .days annab selle pikkuse päevades.
    # Näiteks 1.–3. maini on kaks ööd. Kui öö maksab 6000 senti, on summa 12 000 senti.
    return (lopp - algus).days * oohind
