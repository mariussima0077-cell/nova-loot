# Nova Loot – stare și pași următori

Joc idle RPG SF cu ladă (gen „Endless Loot”). Regulile de lucru: `CLAUDE.md`.
- Joc live: https://mariussima0077-cell.github.io/nova-loot/ (GitHub Pages, ramura `main`)
- Aplicația Android: `android-app/` (Capacitor 8, `com.novaloot.game`, pe tot ecranul, deschide adresa de mai sus) – se construiește singură cu `.github/workflows/android.yml` → pagina **Releases** (`NovaLoot-test-N.apk`).
- Construire joc: `python3 src/build.py X.Y.Z` → `index.html` + `version.json`.

## Notița curentă (30 nov 2026, v0.9.1)
**Făcut:**
- Erou Unit-7 (alergare 8, atac 4, idle 4, înfrângere 4), drona Bolt, lada (4 cadre), fundal Neon City (recolorat pe sectoare).
- Scrap Bot / Void Crawler Lv 1-3 (Sector 1/2/3, apoi ciclu), boss Warden MK-1.
- Efecte luptă, skill-uri (Plasma Nova, Overdrive), lasere dronă/boss – toate din pozele lui Marius.
- Echipament: 8 piese × 3 forme × 6 culori de grad, rame de raritate.
- v0.9.0: ferestre noi (ramă 9-slice, butoane aur/verde/gri, rânduri, carduri), bară XP nouă, bare HP din poze, bară jos cu 5 iconițe (Hero, Summon, Battle, Skills, Drones), CRATE + AUTO OPEN mutate sub ladă.
- v0.9.0: sunete (făcute din cod, WebAudio – fără fișiere), efect la orice apăsare, ecran de start animat cu TAP TO START, animația lăzii (piesa sare din ladă cu lumina gradului), buton SOUND în pagina Hero.
- v0.9.0: update la pornire (banner UPDATE cu bară), service worker, manifest pe tot ecranul, iconița aplicației.

- v0.9.1 (30 nov): fontul Rajdhani e pus în joc (nu mai depinde de internet / de fontul telefonului), titlul SECTOR nu mai intră peste bara de sus în aplicație (zona camerei), nume sub iconițele de jos (HERO, SUMMON, BATTLE, SKILLS, DRONES). Pages pornit, APK android-1 instalat de Marius – merge pe tot ecranul.

**Urmează:**
1. Marius confirmă că a apărut bannerul UPDATE la trecerea 0.9.0 → 0.9.1.
2. Summon (pagina e doar „COMING SOON”) – de stabilit cu Marius ce se invocă (skill-uri / drone) și cu ce monedă.
3. Muzică de fundal: trebuie un fișier audio (din cod se pot face doar efecte scurte).
4. Echilibrul luptei (viteză, cât de repede crești).
5. Pentru Google Play mai târziu: cheie de semnare nouă + secretele GitHub (`KS_BASE64`, `KS_PASS`, `KS_ALIAS`, `KS_KEY_PASS`), cont Play, fișă magazin.

**Lipsesc poze:**
- Promptul 31 (portret mare al eroului pentru pagina Hero) – acum e folosit conceptul mic.
- Opțional: boss Lv 2/3, fundaluri diferite pe sector, rama rotundă de skill și steaua XP nu sunt folosite.

## Fișiere
- `src/template.html` – tot jocul (HTML + CSS + JS), cu `/*ASSETS*/{}` și `__VER__` înlocuite la build.
- `src/art.json` – toate pozele tăiate (data URI). `art/` – originalele lui Marius.
- `tools/art.py`, `art2.py`, `art3.py`, `gear.py` – tăierea pozelor (rulate din folderul cu `art.json`; scot verdele / negrul, taie cadrele).
- `tools/t.py` – test pe telefon simulat (Playwright, 360×760).
- `sw.js`, `version.json`, `manifest.webmanifest`, `icons/`.
