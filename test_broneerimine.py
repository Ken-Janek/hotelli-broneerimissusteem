from datetime import date
from unittest import TestCase
from unittest.mock import Mock

algus = date(2027, 5, 1)
lopp = date(2027, 5, 3)


class BroneerimiseTest(TestCase):
    def test_peab_lubama_kui_eelmine_klient_lahkub_samal_paeval(self):
        from reeglid import kontrolli

        kell = Mock(return_value=algus)
        kontrolli(algus, lopp, [(date(2027, 4, 29), algus)], kell)

    def test_peab_keelduma_kui_ajad_kattuvad(self):
        from reeglid import kontrolli

        with self.assertRaisesRegex(ValueError, "hõivatud"):
            kontrolli(algus, lopp, [(algus, lopp)], Mock(return_value=algus))

    def test_peab_keelduma_kui_algus_on_minevikus(self):
        from reeglid import kontrolli

        with self.assertRaisesRegex(ValueError, "minevikus"):
            kontrolli(algus, lopp, [], Mock(return_value=lopp))
