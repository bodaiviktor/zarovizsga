# zarovizsga — egyszerű webalkalmazás (Flask + SQLite)

Ez egy egyszerű, bemutató webalkalmazás a záróvizsga adminisztrációhoz.
Cél: gyorsan futtatható demo, amiben van bejelentkezés, szerepkörök és egy táblázatos nézet:
- Jegyző (szerkeszthet) és Vizsgáztató (csak olvas).

## Futtatás (lokálisan, egyszerű)
1. Python 3.10+ legyen telepítve.
2. Hozz létre virtuális környezet:
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS / Linux
   venv\Scripts\activate    # Windows PowerShell
   ```
3. Telepítsd a függőségeket:
   ```bash
   pip install -r requirements.txt
   ```
4. Inicializáld az adatbázist (egyszer):
   ```bash
   python init_db.py
   ```
5. Indítsd az appot:
   ```bash
   flask run
   ```
   vagy
   ```bash
   python app.py
   ```
6. Nyisd meg a böngészőt: http://127.0.0.1:5000



## Demo felhasználók (init_db.py létrehozza)

- jegyzo / jegyzo123   (jegyző — szerkeszthet)

- vizsgaztato / vizsga123 (vizsgáztató — csak olvashat)

