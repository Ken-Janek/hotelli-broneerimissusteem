# Testime oleku muutmise reeglit otse, nii et andmebaasi pole vaja.
from unittest import TestCase


class TuhistamiseTest(TestCase):
    def test_peab_tuhistama_kui_broneering_on_aktiivne(self):
        from reeglid import tuhista

        # Esimene argument on funktsiooni tulemus, teine on oodatud olek.
        self.assertEqual(tuhista("aktiivne"), "tühistatud")

    def test_peab_keelduma_kui_broneering_on_juba_tuhistatud(self):
        from reeglid import tuhista

        # Korduv tühistamine peab tekitama vea. with piirab kontrolli järgmise käsuga.
        with self.assertRaises(ValueError):
            tuhista("tühistatud")
