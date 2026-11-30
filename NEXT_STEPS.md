# Nova Loot – stare și pași următori

Joc idle RPG SF cu ladă (gen „Endless Loot”). Regulile de lucru: `CLAUDE.md`.
- Joc live: https://mariussima0077-cell.github.io/nova-loot/ (GitHub Pages, ramura `main`)
- Aplicația Android: `android-app/` (Capacitor 8, `com.novaloot.game`, pe tot ecranul, deschide adresa de mai sus) – se construiește singură cu `.github/workflows/android.yml` → pagina **Releases** (`NovaLoot-test-N.apk`).
- Construire joc: `python3 src/build.py X.Y.Z` → `index.html` + `version.json`.

## Notița curentă (30 nov 2026, v0.11.1)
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

- v0.10.1 (30 nov): bossul (singurul monstru care trage de la distanță) rămâne departe de erou; buton de viteză ×1 / ×1.5 gratis lângă AUTO (`S.spd`).

- v0.11.0 (30 nov): **pozele 36, 37, 38 puse în joc** (`tools/art5.py`; originale `art/icons2.png`, `art/skillfx2.png`, `art/summon.png`). Iconițe proprii pentru Rocket Barrage / Energy Shield / Repair Pulse / Orbital Strike (`sk_*`), tichet (`i_ticket`) și pachet de tichete (`i_ticket10`, pe butonul ×10), banner în pagina SUMMON (`summon_bn`). Efecte noi în luptă: rachetele zboară de la erou la monstru (`rk`) și explodează (`rx`), scutul e sfera hexagonală (`sh0/sh1`), Repair = cercul verde cu plusuri (`rp0/rp1`), Orbital = fascicul subțire apoi gros (`ob0/ob1`), lovitura vine când cade fasciculul gros. Duratele efectelor: `FXT`.

- v0.11.1 (30 nov): **scrisul verificat pe toate paginile** – textul butoanelor cu două rânduri, valorile din rânduri (tichete, gems), rândul skill-ului ales, „BUY + SUMMON”, etichetele de sub skill-uri și numele pieselor nu mai ies peste rame (bloc CSS „v0.11.1” la sfârșitul `<style>`).

**Urmează:**
1. Marius face pozele 33, 31 și 40-46 (prompturi date în chat pe 30 nov); eu le pun în joc.
2. **Mega boss Lv 1/2/3** (cerut de Marius): „Titan MK-1/2/3”, apare la sfârșitul sectorului (stage X-10?) – de stabilit cu Marius când vin pozele; Warden rămâne boss de stage.
3. Marius spune dacă mărimea eroului (+10 %) și a dronei (+5 %) e bună.
4. Muzică de fundal: trebuie un fișier audio.
5. Echilibrul luptei și al summon-ului (șanse, câte tichete se câștigă).
6. Pentru Google Play mai târziu: cheie de semnare nouă + secretele GitHub, cont Play, fișă magazin.

**Lipsesc poze:**
- 33 (erou tras 8 cadre), 31 (portret mare erou).
- Skill-urile Shock și Surge (dacă rămân în joc) folosesc încă efectele Nova / Overdrive.
- Opțional: boss Lv 2/3, fundaluri diferite pe sector.

## Planșe cerute lui Marius și încă neprimite (cum se taie când vin)
Toate 1536x1024 dacă nu scrie altfel; personaje/iconițe pe verde, efecte pe negru. Prompturile sunt în chatul din 30 nov (numerotate).
- **33 – erou tras, 8 cadre** (4×2): aim, glow, fire, recul max, 2× revenire, aproape aim, aim. → `h_atk0..7` (acum sunt 4: `h_atk0..3`; în `draw()` schimbă `Math.min(3,...*4)` în `Math.min(7,...*8)`). Taie cu `frames()` + ancoră `feet`, canvas înalt 426 px (ca în `art2.py`).
- **31 – portret mare erou** 1024×1536 pe verde → `h_port` în `heroM()`.
- **40 / 41 / 42 – Mega boss Titan MK-1 / MK-2 / MK-3** pe verde, 4×2 (8 cadre): idle ×4, charge, fire, hurt, destroyed → `mb1_0..7`, `mb2_*`, `mb3_*`. Înalt (mech în picioare), ~200*U în joc.
- **43 – Scrap Bot mers 8 cadre** (4×2), **44 – Void Crawler mers 8 cadre** (4×2) → `s_walk0..7`, `v_walk0..7` (acum 4; în `draw()` `%4` → `%8`). Lv 2/3: aceeași planșă recolorată din cod sau planșe noi mai târziu.
- **45 – ladă deschidere 8 cadre** (4×2) → `c_0..7` (acum 4).
- **46 – explozie 8 cadre** pe negru (4×2) → `ex0..7` (acum 4).
- Opțional: boss Lv 2 / Lv 3 (aceeași planșă 3×2 ca `art/boss.png`), fundaluri pe sector.

## Cum continui într-un chat nou
Marius scrie „continuăm Nova Loot”. Claude: atașează repository-ul `mariussima0077-cell/nova-loot` (push), citește `CLAUDE.md` + acest fișier, lucrează în `src/template.html`, construiește cu `python3 src/build.py X.Y.Z`, testează cu `tools/t.py` (scrie capturi; are nevoie de `out/index.html` – vezi calea din script), urcă pe `main`. Pozele noi: copiate în `art/`, tăiate cu un script nou în `tools/` (model: `art4.py`), adăugate în `src/art.json`.

## Fișiere
- `src/template.html` – tot jocul (HTML + CSS + JS), cu `/*ASSETS*/{}` și `__VER__` înlocuite la build.
- `src/art.json` – toate pozele tăiate (data URI). `art/` – originalele lui Marius.
- `tools/art.py`, `art2.py`, `art3.py`, `gear.py` – tăierea pozelor (rulate din folderul cu `art.json`; scot verdele / negrul, taie cadrele).
- `tools/t.py` – test pe telefon simulat (Playwright, 360×760).
- `sw.js`, `version.json`, `manifest.webmanifest`, `icons/`.
