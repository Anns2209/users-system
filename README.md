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


Zakaj izbrane tehnologije?

Flask: Izbrala sem Python z Flask, ker je lahek, enostaven za učenje in omogoča zelo hitro postavitev API-ja brez kompleksnih nastavitev. Flask ponuja pregledno strukturo kode, dobro dokumentacijo ter preprosto integracijo z relacijskimi bazami, kar je bilo idealno za ta projekt. V primerjavi z Rustom, Javo ali JavaScript ogrodji sem lahko funkcionalnosti implementirala hitreje in z manj začetne konfiguracije.
SQLite: idealen za manjše projekte, saj ne zahteva ločene namestitve in konfiguracije.
HTML: Lažje vzdrževanje za manjše projekte z manj logike na strani odjemalca v primerjavi z Reacta ki je bolj ustrezen za obsežne aplikacije s kompleksnimi uporabniškimi vmesniki.
Docker: zagotavlja, da celotna aplikacija deluje neodvisno od lokalnih nastavitev.