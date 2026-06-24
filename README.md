Users Management System

Aplikacija omogoča:

Dodajanje novega uporabnika
Prikaz seznama vseh uporabnikov
Prikaz uporabnikov, katerim pogodba poteče v naslednjih 30 dneh

API

GET /users – vrne vse uporabnike iz baze.
GET /users/expiring-contracts – vrne vse uporabnike, katerim pogodba poteče v naslednjih 30 dneh.
POST /users – doda novega uporabnika v bazo (ime ne sme biti podvojeno).
Podatki se pridobijo iz relacijske baze podatkov (SQLite).

Frontend

Obrazec za dodajanje novega uporabnika
Seznam vseh uporabnikov
Seznam uporabnikov z iztekajočo pogodbo (30 dni)

Tehnologije

Python + Flask – za enostavno in hitro izdelavo REST API-ja
SQLite – lahka relacijska baza, ki ne potrebuje posebne konfiguracije
HTML, CSS, JavaScript (Vanilla) – preprost in hiter razvoj frontenda brez kompleksnega frameworka
Docker – omogoča, da backend, frontend in baza delujejo v izoliranih okoljih


Namestitev in zagon v Dockerju

Kloniraj repozitorij:
git clone https://github.com/tvoje-ime/users-management.git
cd users-management

Zaženi:
docker-compose up --build
Odpri aplikacijo v brskalniku:
http://localhost:5500

