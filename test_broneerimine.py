# TestCase annab meile kontrollimeetodid. Mock asendab testis kalendri.
from datetime import date
from unittest import TestCase
from unittest.mock import Mock

# Kasutame igal käivitusel samu kuupäevi, et tulemus ei sõltuks tänasest päevast.
algus = date(2027, 5, 1)
lopp = date(2027, 5, 3)


class BroneerimiseTest(TestCase):
    def test_peab_lubama_kui_eelmine_klient_lahkub_samal_paeval(self):
        from reeglid import kontrolli

        # Kui programm kutsub välja kell(), saab ta alati vastuseks 1. mai 2027.
        kell = Mock(return_value=algus)
        # Eelmine klient lahkub 1. mail. Kui kontrolli ei tekita viga, on test läbitud.
        kontrolli(algus, lopp, [(date(2027, 4, 29), algus)], kell)

    def test_peab_keelduma_kui_ajad_kattuvad(self):
        from reeglid import kontrolli

        # Kontrollime nii vea tüüpi kui ka seda, et teates esineks sõna „hõivatud“.
        with self.assertRaisesRegex(ValueError, "hõivatud"):
            kontrolli(algus, lopp, [(algus, lopp)], Mock(return_value=algus))

    def test_peab_keelduma_kui_algus_on_minevikus(self):
        from reeglid import kontrolli

        # Kell näitab 3. maid, seega 1. mai on juba möödas. Tühi loend [] tähendab,
        # et ühtegi varasemat broneeringut pole ja viga peab tulema kuupäevast.
        with self.assertRaisesRegex(ValueError, "minevikus"):
            kontrolli(algus, lopp, [], Mock(return_value=lopp))
