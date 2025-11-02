# Záróvizsga digitális adminisztrációs felület — Teljes projektcsomag

Ez a csomag tartalmaz egy működőképes minimális prototípust: backend (Node.js + Express), frontend (React stubs), PostgreSQL séma és seed, Docker Compose konfiguráció és részletes telepítési/bemutatási útmutató.

## Tartalom
- backend/: Node.js Express alapok (index.js, db.js, package.json, Dockerfile)
- frontend/: React (Vite) váz (alap fájlok, package.json)
- db/: init.sql (séma) és seed.sql (példaadatok)
- docker-compose.yml
- README.md (ez a fájl)

## Gyors indítás (ajánlott: Docker Compose)
1. Telepítsd a Docker-t és Docker Compose-t a gépedre.
2. Csomag kicsomagolása után, a projekt gyökérmappájában futtasd:
   ```bash
   docker compose up --build
   ```
3. A backend alapértelmezés szerint a `http://localhost:4000` címen lesz elérhető.
   A frontend (ha Dockerrel indítod) a `http://localhost:3000` címen.
4. A Postgres induláskor lefuttatja a `db/init.sql` és `db/seed.sql` fájlokat, amelyek feltöltik a séma és példaadatokat.

## Lokális fejlesztés nélkül Docker nélkül
### Postgres
1. Indítsd a Postgres-t (pl. Docker):
   ```bash
   docker run --name demo-postgres -e POSTGRES_PASSWORD=exampass -e POSTGRES_USER=examuser -e POSTGRES_DB=examdb -p 5432:5432 -v $(pwd)/db:/docker-entrypoint-initdb.d -d postgres:15
   ```
2. Ez lefuttatja az init és seed SQL-eket is.

### Backend
1. Nyisd meg a `backend/` könyvtárat.
2. `npm install`
3. Állíts be környezeti változókat (vagy `.env` fájlt):
   - `DATABASE_URL=postgres://examuser:exampass@localhost:5432/examdb`
   - `JWT_SECRET=valami_secret`
4. `node src/index.js` (vagy `npx nodemon src/index.js` ha nodemon telepítve)

### Frontend (fejlesztői mód)
1. Nyisd meg a `frontend/` könyvtárat.
2. `npm install`
3. Állítsd be a `VITE_API_BASE=http://localhost:4000/api` környezeti változót.
4. `npm run dev` és nyisd meg `http://localhost:3000`.

## GitHub — hogyan töltsd fel privát repo-ba
1. Hozz létre GitHub fiókot: https://github.com/join
2. Hozz létre egy új repository-t -> válaszd a **Private** opciót.
3. A projekt mappájában futtasd (példa HTTPS módszer):
   ```bash
   git init
   git add .
   git commit -m "Initial import of exam administration prototype"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```
   > Ha HTTPS használatával pusholsz, GitHub kérni fog hitelesítést: használj Personal Access Tokent (PAT) a jelszó helyett.

### SSH beállítás (opcionális, kényelmesebb)
1. Generálj SSH kulcsot (ha még nincs): `ssh-keygen -t ed25519 -C "your_email@example.com"`
2. Másold a publikus kulcsot (`~/.ssh/id_ed25519.pub`) GitHub fiókod Settings -> SSH and GPG keys -> New SSH key.
3. Ekkor a távoli URL-hez SSH-t használhatsz: `git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO.git`

## Bemutatási forgatókönyvek
1. Indítsd a szolgáltatásokat Docker Compose-szal.
2. Menj a frontendre, jelentkezz be (ha seed-ben létrehozott user van), vagy használd az API-val Postman-ban a /api/auth/login endpointot a létrehozott userrel.
3. Hallgató keresése, vizsga rögzítése (válassz tételt, jegyet, megjegyzést).
4. Ellenőrizd az `audit_logs` táblát (pl. pgAdmin, DBeaver vagy psql segítségével).

## További megjegyzések
- A kód váz már tartalmaz alapfunkciókat: auth, hallgatók lekérése, tárgyak/tételek, vizsga rögzítés és audit log beiktatása.
- Éles használathoz erősebb biztonsági intézkedések és GDPR megfelelés szükséges.

Köszönöm, hogy rábíztad a projekt előkészítését — a ZIP-ben minden fájl megtalálható, amelyet a dokumentumban is leírtam.
