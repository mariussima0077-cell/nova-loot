# Nova Loot – stare și pași următori

Joc idle RPG SF cu ladă (gen „Endless Loot”). Regulile de lucru: `CLAUDE.md`.
- Joc live: https://mariussima0077-cell.github.io/nova-loot/ (GitHub Pages, ramura `main`)
- Aplicația Android: `android-app/` (Capacitor 8, `com.novaloot.game`, pe tot ecranul, deschide adresa de mai sus) – se construiește singură cu `.github/workflows/android.yml` → pagina **Releases** (`NovaLoot-test-N.apk`).
- Construire joc: `python3 src/build.py X.Y.Z` → `index.html` + `version.json`.

## Notița curentă (30 nov 2026, v0.10.0)
**Făcut:**
- Erou Unit-7 (alergare 8, atac 4, idle 4, înfrângere 4), drona Bolt, lada (4 cadre), fundal Neon City (recolorat pe sectoare).
- Scrap Bot / Void Crawler Lv 1-3 (Sector 1/2/3, apoi ciclu), boss Warden MK-1.
- Efecte luptă, skill-uri (Plasma Nova, Overdrive), lasere dronă/boss – toate din pozele lui Marius.
- Echipament: 8 piese × 3 forme × 6 culori de grad, rame de raritate.
- v0.9.0: ferestre noi (ramă 9-slice, butoane aur/verde/gri, rânduri, carduri), bară XP nouă, bare HP din poze, bară jos cu 5 iconițe (Hero, Summon, Battle, Skills, Drones), CRATE + AUTO OPEN mutate sub ladă.
- v0.9.0: sunete (făcute din cod, WebAudio – fără fișiere), efect la orice apăsare, ecran de start animat cu TAP TO START, animația lăzii (piesa sare din ladă cu lumina gradului), buton SOUND în pagina Hero.
- v0.9.0: update la pornire (banner UPDATE cu bară), service worker, manifest pe tot ecranul, iconița aplicației.

- v0.9.1 (30 nov): fontul Rajdhani e pus în joc (nu mai depinde de internet / de fontul telefonului), titlul SECTOR nu mai intră peste bara de sus în aplicație (zona camerei), nume sub iconițele de jos (HERO, SUMMON, BATTLE, SKILLS, DRONES). Pages pornit, APK android-1 instalat de Marius – merge pe tot ecranul.

- v0.10.0 (30 nov): **SUMMON de skill-uri** – tichete (`S.tk`, start 5; boss +3, la fiecare 2 stage-uri +1), 2 summon gratis pe zi, ×1 și ×10, tichetele lipsă se cumpără cu gems (100 gems = 1 tichet, cu confirmare). 6 skill-uri (Plasma Nova, Overdrive, Rocket Barrage, Energy Shield, Repair Pulse, Orbital Strike), fiecare în 5 grade Common→Legendary (`SKG` = ×1 / 1.25 / 1.6 / 2.1 / 2.8); grad mai mare = upgrade de grad, dubluri = nivel (max 10, +10 %/nivel). Pagina SKILLS: grilă, 2 sloturi de echipat, AUTO CAST, buton SUMMON. Iconița Summon de jos = pagina de summon.
- v0.10.0: erou alergare 12 cadre, dronă plutire 8 + tras 8 cadre; erou +10 %, dronă +5 % (cerut de Marius, să vadă diferența).

**Urmează:**
1. Marius face pozele 33 și 36-39; eu le pun în joc (iconițele noi de skill sunt acum cele vechi recolorate – temporar).
2. Marius spune dacă mărimea eroului (+10 %) și a dronei (+5 %) e bună.
3. Muzică de fundal: trebuie un fișier audio.
4. Echilibrul luptei și al summon-ului (șanse, câte tichete se câștigă).
5. Pentru Google Play mai târziu: cheie de semnare nouă + secretele GitHub, cont Play, fișă magazin.

**Lipsesc poze:**
- 33 (erou tras 8 cadre), 36 (tichet + 4 iconițe de skill noi), 37 (efecte skill-uri noi), 38 (banner Summon), 31 (portret mare erou).
- Efectele pentru Rocket / Shield / Repair / Orbital folosesc acum efectele existente (explozie, inel Nova, sfera laserului).
- Opțional: boss Lv 2/3, fundaluri diferite pe sector.

## Fișiere
- `src/template.html` – tot jocul (HTML + CSS + JS), cu `/*ASSETS*/{}` și `__VER__` înlocuite la build.
- `src/art.json` – toate pozele tăiate (data URI). `art/` – originalele lui Marius.
- `tools/art.py`, `art2.py`, `art3.py`, `gear.py` – tăierea pozelor (rulate din folderul cu `art.json`; scot verdele / negrul, taie cadrele).
- `tools/t.py` – test pe telefon simulat (Playwright, 360×760).
- `sw.js`, `version.json`, `manifest.webmanifest`, `icons/`.
