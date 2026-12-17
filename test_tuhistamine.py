from unittest import TestCase


class TuhistamiseTest(TestCase):
    def test_peab_tuhistama_kui_broneering_on_aktiivne(self):
        from reeglid import tuhista

        self.assertEqual(tuhista("aktiivne"), "tühistatud")

    def test_peab_keelduma_kui_broneering_on_juba_tuhistatud(self):
        from reeglid import tuhista

        with self.assertRaises(ValueError):
            tuhista("tühistatud")
