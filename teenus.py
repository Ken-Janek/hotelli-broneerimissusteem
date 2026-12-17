# select koostab päringu. Mudelid kirjeldavad tabeleid ja reeglid.py kontrollib tegevusi.
from sqlalchemy import select
from mudelid import Broneering, Tuba
from reeglid import kontrolli, tuhista, hind


def broneeri(seanss, number, klient, algus, lopp):
    # where piirab otsingu toa numbriga. scalar annab ühe toa või väärtuse None.
    tuba = seanss.scalar(select(Tuba).where(Tuba.number == number))
    # strip eemaldab servadest tühikud. Ainult tühikuid sisaldav nimi jääb tühjaks.
    if not tuba or not klient.strip():
        raise ValueError("Kontrolli toa numbrit ja kliendi nime.")
    # Küsime ainult selle toa aktiivsete broneeringute kuupäevi.
    # Tühistatud broneeringud ei takista sama aja kasutamist.
    ajad = seanss.execute(select(Broneering.algus, Broneering.lopp).where(
        Broneering.tuba_id == tuba.id, Broneering.olek == "aktiivne"))
    # Kui kontroll leiab vea, katkeb funktsioon enne uue kirje loomist.
    kontrolli(algus, lopp, ajad)
    kirje = Broneering(tuba_id=tuba.id, klient=klient.strip(), algus=algus, lopp=lopp)
    # add lisab objekti seanssi. flush saadab muudatuse baasi, et saaksime uue ID.
    # Tehingu kinnitab rakendus.py alles siis, kui tegevus õnnestub.
    seanss.add(kirje)
    seanss.flush()
    return kirje.id


def leia_broneering(seanss, tunnus):
    # get otsib primaarvõtme ehk broneeringu ID järgi. Puuduva kirje korral saame None.
    kirje = seanss.get(Broneering, tunnus)
    if kirje is None:
        raise ValueError("Broneeringut ei leitud.")
    return kirje


def tuhista_broneering(seanss, tunnus):
    kirje = leia_broneering(seanss, tunnus)
    # Paremal kontrollime senist olekut ja vasakul määrame objektile uue oleku.
    kirje.olek = tuhista(kirje.olek)



def broneeringu_hind(seanss, tunnus):

    kirje = leia_broneering(seanss, tunnus)
    # Toa hinda vajame alles siin. Leiame toa broneeringusse salvestatud välisvõtme järgi.
    tuba = seanss.get(Tuba, kirje.tuba_id)
    return hind(kirje.algus, kirje.lopp, tuba.oohind)

