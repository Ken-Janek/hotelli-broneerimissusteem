from datetime import date


def kontrolli(algus, lopp, ajad, kell=date.today):
    if algus < kell():
        raise ValueError("Saabumine on minevikus.")
    if lopp <= algus:
        raise ValueError("Lahkumine peab olema pärast saabumist.")
    for saabumine, lahkumine in ajad:
        if algus < lahkumine and saabumine < lopp:
            raise ValueError("Tuba on hõivatud.")


def tuhista(olek):
    if olek != "aktiivne":
        raise ValueError("Broneering on juba tühistatud.")
    return "tühistatud"


def hind(algus, lopp, oohind):
    if lopp <= algus:
        raise ValueError("Vaja on vähemalt üht ööd.")
    return (lopp - algus).days * oohind
