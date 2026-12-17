from sqlalchemy import select
from mudelid import Broneering, Tuba
from reeglid import kontrolli


def broneeri(seanss, number, klient, algus, lopp):
    tuba = seanss.scalar(select(Tuba).where(Tuba.number == number))
    if not tuba or not klient.strip():
        raise ValueError("Kontrolli toa numbrit ja kliendi nime.")
    ajad = seanss.execute(select(Broneering.algus, Broneering.lopp).where(
        Broneering.tuba_id == tuba.id))
    kontrolli(algus, lopp, ajad)
    kirje = Broneering(tuba_id=tuba.id, klient=klient.strip(), algus=algus, lopp=lopp)
    seanss.add(kirje)
    seanss.flush()
    return kirje.id
