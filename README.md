# Hotelli broneerimissüsteem

TAK25 · [GitHubi hoidla](https://github.com/Ken-Janek/hotelli-broneerimissusteem)

Vastuvõtutöötaja saab broneerida toa, tühistada broneeringu ja vaadata selle hinda. Toad 101 ja 102 maksavad 60 € öö kohta, tuba 201 maksab 90 €.

## Käivitamine Windowsis

Ava PowerShell projekti kaustas. Vajad Python 3.12 koos pipiga. Kui kasutad käsku python, asenda esimesel real py -3.12 sõnaga python.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe rakendus.py
```

Aktiivses virtuaalkeskkonnas saab Make'i olemasolul kasutada ka käske `make migrate`, `make test` ja `make dev`. Vaikimisi luuakse hotell.db. Teise SQLite’i faili jaoks kopeeri .env.example failiks .env ja muuda ANDMEBAAS väärtust enne migratsiooni.

## Proovimine

1. Vali 1, sisesta tuba 101, kliendi nimi ning homne ja ülehomne kuupäev kujul AAAA-KK-PP. Jäta väljastatud broneeringu number meelde.
2. Proovi sama aega uuesti. Rakendus teatab, et tuba on hõivatud.
3. Vali 3 ja sisesta broneeringu number. Ühe öö hind on 60,00 €.
4. Vali 2 ja sisesta sama number. Tuba on taas vaba. Vali 0 väljumiseks.

## Reeglid ja andmed

- Saabumine võib olla täna või tulevikus. Lahkumine peab olema hiljem. Kaks perioodi kattuvad, kui kumbki algab enne teise lõppu. Lahkumispäeval saab järgmine klient sisse kolida.
- Ainult aktiivse broneeringu saab tühistada. Kirje säilib andmebaasis.
- Hind on ööde arv korda toa praegune ööhind sentides. Lahkumispäeva eest tasu ei lisandu.

reeglid.py sisaldab ärireegleid. teenus.py kasutab SQLAlchemy mudeleid failist mudelid.py. Tuba.number on unikaalne ja Broneering.tuba_id viitab toa primaarvõtmele. Alembicu versioonid 001–003 lisavad järjest tabelid, oleku ja hinna.

Saadavuse kontroll küsib korraga ainult valitud toa aktiivsete broneeringute kuupäevad. Hinna leidmisel laaditakse üks tuba vajaduse järgi. Kirjutamisel võtab rakendus SQLite’i kirjutusluku enne saadavuse kontrolli. Vea korral pöörab seanss tehingu tagasi.

## Testiraport

Windows, Python 3.12.16. Käsk `python -m pytest -q` andis tulemuse `7 passed in 0.18s`. Kolm testi kontrollivad broneerimist, kaks tühistamist ja kaks hinda. Mock asendab tänase kuupäeva. Ühiktestid ei kasuta andmebaasi ega genereeritud tunnuseid.

Kontrollisin eraldi tühjal andmebaasil migratsioone ja menüüd. Kaks ööd toas 101 maksid 120,00 €. Kattuv broneering ja korduv tühistamine lükati tagasi. Pärast tühistamist sai sama aja uuesti broneerida.

Harude ja testjuhtitud arenduse sammude vaatamiseks käivita `git log --graph --oneline --all`.
