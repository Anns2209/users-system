# Users Management System

[![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)](https://www.docker.com/) [![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)](https://www.python.org/) [![Flask](https://img.shields.io/badge/Flask-REST%20API-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)

Spletna aplikacija za upravljanje uporabnikov in spremljanje pogodbenih rokov. Projekt vključuje REST API, enostaven spletni uporabniški vmesnik ter SQLite podatkovno bazo, vse komponente pa je mogoče zagnati z Docker Compose.

## Funkcionalnosti

- dodajanje novih uporabnikov,
- vnos in preverjanje polja za ime, e-pošto in datum poteka pogodbe,
- preprečevanje podvojenih uporabniških imen ne glede na velikost črk,
- prikaz vseh uporabnikov, razvrščenih po datumu poteka pogodbe,
- prikaz uporabnikov, katerih pogodba poteče v naslednjih 30 dneh.

## Tehnologije

| Plast | Tehnologije |
| --- | --- |
| Backend | Python 3, Flask, Flask-SQLAlchemy, Flask-CORS |
| Podatkovna baza | SQLite |
| Frontend | HTML5, CSS3, JavaScript |
| Virtualizacija | Docker, Docker Compose |

## Zgradba projekta

```text
users-system/
├── backend/
│   ├── app.py              # Flask aplikacija in REST API
│   ├── requirements.txt    # Python odvisnosti
│   ├── users.db            # SQLite podatkovna baza
│   └── Dockerfile
├── frontend/
│   ├── index.html          # uporabniški vmesnik
│   ├── style.css           # stilizacija
│   ├── script.js           # komunikacija z API-jem
│   └── Dockerfile
└── docker-compose.yml      # povezava backend in frontend storitev
```

## Zagon projekta

### Predpogoji

- [Docker](https://docs.docker.com/get-docker/) z Docker Compose
- Git

### Namestitev

1. Klonirajte repozitorij:

```bash
git clone https://github.com/Anns2209/users-system.git
cd users-system
```

2. Zgradite vsebino in zaženite storitve:

```bash
docker compose up --build
```

3. Odprite aplikacijo v brskalniku:

```text
http://localhost:5500
```

Backend API je dostopen na `http://localhost:5100`.

Zaustavitev storitev:

```bash
docker compose down
```

## REST API

Osnovni URL: `http://localhost:5100`

| Metoda | Končna točka | Opis |
| --- | --- | --- |
| `GET` | `/users` | Vrne vse uporabnike, razvrščene po datumu poteka pogodbe. |
| `GET` | `/users/expiring-contracts` | Vrne uporabnike, katerih pogodba poteče v naslednjih 30 dneh. |
| `POST` | `/users` | Doda novega uporabnika. |

### Primer zahteve `POST /users`

```json
{
  "name": "Ana Novak",
  "email": "ana@example.com",
  "contract_end": "2026-12-31"
}
```

Uspešna zahteva vrne HTTP status `201 Created`.

| Status | Pomen |
| --- | --- |
| `400` | Manjka obvezno polje ali datum ni v formatu `YYYY-MM-DD`. |
| `409` | Uporabniško ime že obstaja. |
| `201` | Uporabnik je bil uspešno dodan. |

## Lokalni razvoj brez Dockerja

Backend:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Frontend lahko zaženete s poljubnim statičnim strežnikom, na primer:

```bash
cd frontend
npx http-server -p 5500
```

## Znane omejitve

- podatkovna baza SQLite je primerna za razvoj in manjše projekte, a ne za zahtevne večuporabniške delovne obremenitve,
- podatki niso šifrirani in aplikacija nima sistema prijave ali upravljanja vlog,
- projekt nima avtomatiziranega nabora testov.

## Avtor

[GitHub](https://github.com/Anns2209)
