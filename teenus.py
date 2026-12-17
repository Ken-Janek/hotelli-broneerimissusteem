from sqlalchemy import select
from mudelid import Broneering, Tuba
from reeglid import kontrolli, tuhista


def broneeri(seanss, number, klient, algus, lopp):
    tuba = seanss.scalar(select(Tuba).where(Tuba.number == number))
    if not tuba or not klient.strip():
        raise ValueError("Kontrolli toa numbrit ja kliendi nime.")
    ajad = seanss.execute(select(Broneering.algus, Broneering.lopp).where(
        Broneering.tuba_id == tuba.id, Broneering.olek == "aktiivne"))
    kontrolli(algus, lopp, ajad)
    kirje = Broneering(tuba_id=tuba.id, klient=klient.strip(), algus=algus, lopp=lopp)
    seanss.add(kirje)
    seanss.flush()
    return kirje.id


def leia_broneering(seanss, tunnus):
    kirje = seanss.get(Broneering, tunnus)
    if kirje is None:
        raise ValueError("Broneeringut ei leitud.")
    return kirje


def tuhista_broneering(seanss, tunnus):
    kirje = leia_broneering(seanss, tunnus)
    kirje.olek = tuhista(kirje.olek)



def broneeringu_hind(seanss, tunnus):
    from reeglid import hind
    kirje = leia_broneering(seanss, tunnus)
    return hind(kirje.algus, kirje.lopp, seanss.get(Tuba, kirje.tuba_id).oohind)
