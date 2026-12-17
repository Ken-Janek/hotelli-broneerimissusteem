# pytest leiab test_ algusega meetodid ka unittest.TestCase klassidest.
from datetime import date
from unittest import TestCase


class HinnaTest(TestCase):
    def test_peab_arvestama_kaht_ood_kui_lahkumine_on_ulehomme(self):
        from reeglid import hind

        # assertEqual võrdleb tegelikku tulemust oodatud summaga. 2 × 5999 = 11998 senti.
        self.assertEqual(hind(date(2027, 1, 1), date(2027, 1, 3), 5999), 11998)

    def test_peab_keelduma_kui_oode_arv_on_null(self):
        from reeglid import hind

        # assertRaises ootab ValueErrori tekkimist. Kui funktsioon tagastab hinna, test ebaõnnestub.
        with self.assertRaises(ValueError):
            hind(date(2027, 1, 1), date(2027, 1, 1), 5999)
