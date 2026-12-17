from datetime import date


def kontrolli(algus, lopp, ajad, kell=date.today):
    if algus < kell():
        raise ValueError("Saabumine on minevikus.")
    if lopp <= algus:
        raise ValueError("Lahkumine peab olema pärast saabumist.")
    for a, b in ajad:
        if algus < b and a < lopp:
            raise ValueError("Tuba on hõivatud.")
