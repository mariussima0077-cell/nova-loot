# Nova Loot – stare și pași următori

Joc idle RPG SF cu ladă (gen „Endless Loot”). Regulile de lucru: `CLAUDE.md`.
- Joc live: https://mariussima0077-cell.github.io/nova-loot/ (GitHub Pages, ramura `main`)
- Aplicația Android: `android-app/` (Capacitor 8, `com.novaloot.game`, pe tot ecranul, deschide adresa de mai sus) – se construiește singură cu `.github/workflows/android.yml` → pagina **Releases** (`NovaLoot-test-N.apk`).
- Construire joc: `python3 src/build.py X.Y.Z` → `index.html` + `version.json`.

## Notița curentă (30 nov 2026, v0.25.0)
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

- v0.12.0 (30 nov): **pozele 33, 40-46 puse în joc** (`tools/art6.py`; originale `art/atk8.png`, `scrap_walk8.png`, `crawler_walk8.png`, `crate8.png`, `ex8.png`, `titan1/2/3.png`). Erou tras 8 cadre (`h_atk0..7`), Scrap Bot și Void Crawler Lv 1 mers 8 cadre (`s_walk0..7`, `v_walk0..7`; Lv 2/3 au încă 4 – codul alege singur după `IM[P+'walk7']`), lada 8 cadre (`c_0..7`, `crateAnim()`), explozie 8 cadre (`ex0..7`, 0.6 s).
- v0.12.0: **MEGA BOSS Titan MK-1/2/3** (`mb1_0..7`, `mb2_*`, `mb3_*`: idle ×4, charge, fire, hurt, destroyed). Apare la ultimul val din stage X-10 (sfârșitul sectorului), nivelul = nivelul sectorului (Sector 1 → MK-1, 2 → MK-2, 3 → MK-3, apoi ciclu). În cod: `e.mega` (tipul rămâne `'boss'`), HP ×13, atac ×2.1, aur ×24, recompensă +15 keys, +30 gems, +6 tichete; trage cu laser de la distanță ca Warden, la moarte rămâne epava + 4 explozii. Warden MK-1 rămâne bossul de la X-5.

- v0.13.0 (30 nov): **pagina SUMMON refăcută cu animații** (pozele 50-53, `tools/art7.py`; originale `art/summon2.png`, `portal_burst.png`, `capsule.png`, `reveal.png`). Scena portalului `sm_bg` cu vârtej care se rotește (`sm_p1`, `sm_p2`); la summon: vârtejul accelerează → explozia portalului `sm_p0..7` + flash + scuturare → capsulele `sm_c0..7` ies pe rând și se deschid → skill-ul apare cu lumina gradului (`sm_r0..3` recolorate cu `hue-rotate` pe grad, `sm_g0..3` aurii la Legendary) → numele celui mai bun skill + butoanele SKILLS / AGAIN. TAP TO SKIP sare animația. Codul: `smStage()`, `doSummon()`, `smTok` (orice altă fereastră oprește animația). Fereastra e blocată cât timp rulează.
- v0.13.0: **portretul mare al eroului** (poza 31, `art/hero_portrait.png` → `h_port`) în pagina Hero.

- v0.13.1 (30 nov): pozele 54, 55, 56 în joc (`tools/art8.py`): mers 8 cadre pentru Scrap Bot Lv 2, Scrap Bot Lv 3 și Void Crawler Lv 2. Poza 57 (Void Crawler Lv 3) primită a fost greșită (doar 4 cadre de mers + atac/hurt) – nefolosită, de refăcut. Codul e pregătit pentru atac cu 8 cadre (`P+'atk0..7'`, folosit singur dacă există `atk7`).

- v0.14.0 (30 nov, cerut de Marius): **4 skill-uri echipate deodată** (`S.eq` = 4 sloturi, pot fi `null`; `B.sk` = 4 cooldown-uri; 4 butoane `sk0..sk3` în luptă, 46 px) și **AUTO EQUIP** (`S.autoEq`, pornit implicit și pentru salvările vechi): echipează singur cele 4 cele mai tari skill-uri după `skM()` (grad × nivel) la pornire și după fiecare summon (`autoEquip()`). Pagina SKILLS: EQUIP / REMOVE (pune în primul slot liber sau înlocuiește cel mai slab; oprește AUTO EQUIP), AUTO EQUIP ON/OFF, AUTO CAST, SUMMON. `fixEq()` curăță sloturile greșite.

- v0.15.0 (30 nov): pozele 57, 58, 59, 60, 61 în joc (`tools/art8.py`, listele `SETS` și `ATK`): Void Crawler Lv 3 mers 8 cadre; **atac 8 cadre** pentru Scrap Bot Lv 1 / 2 / 3 și Void Crawler Lv 1. Atacul monștrilor durează 0.48 s, iar lovitura cade pe erou când gheara / gura ajunge la el (`e.pend`, la `e.aT<=0.2`), nu la început. Poza 62 primită (Void Crawler Lv 2 atac) e alt monstru decât cel din joc – nefolosită.

- v0.15.1 (30 nov): **iPhone** – taguri `apple-mobile-web-app-*` + `apple-touch-icon`: din Safari, Share → „Add to Home Screen” deschide jocul pe tot ecranul, cu iconița lui. Marius îl încearcă pe iPhone (netestat de mine pe iPhone real).

- v0.15.2 (30 nov): pozele 62 și 63 în joc – atac 8 cadre pentru Void Crawler Lv 2 și Lv 3. **Toți cei 6 monștri au acum mers 8 cadre + atac 8 cadre.**

- v0.16.0 (30 nov): **pozele 64-71 în joc** (`tools/art9.py`; originale `art/boss1/2/3.png`, `bg2.png`, `bg3.png`, `nova8.png`, `od8.png`, `idle8.png`). Warden MK-1 / MK-2 / MK-3 cu 8 cadre (`b_0..7`, `b2_*`, `b3_*`: idle ×4, charge, fire, hurt la critică, destroyed care cade la moarte), nivelul după sector ca la monștri; MK-2 trage cu laser cyan. Fundaluri proprii: Sector 1 Neon City, Sector 2 Industrial Zone (`bg2_far/near`), Sector 3 Alien Hive (`bg3_far/near`), apoi ciclu – fără recolorare din cod (`bgFor(10+sec%3)`). Plasma Nova 8 cadre (`nv0..7`), Overdrive 8 cadre (`od0..7`), erou idle 8 cadre (`h_idle0..7`).

- v0.17.0 (30 nov, cerut de Marius): **DRONE CORES** – resursă nouă (`S.core`, start 10; salvările vechi primesc 10 + 3 × nivelul dronei). Drona se upgradează DOAR cu cores (cost `3+floor(lv*0.9)`), nu cu aur. Câștig: +2 la fiecare stage, +5 boss Warden, +15 Titan. Max Lv 50.
- v0.17.0: **formele dronei** (`DFORM`): BOLT Lv 1, HORNET Lv 10, RAPTOR Lv 20, PHANTOM Lv 30, SENTINEL Lv 40. Fiecare formă: +15 % damage, trage mai des (1.8 → 1.6 → 1.4 → 1.2 → 1.0 s), +4 % mărime. Butonul devine verde EVOLVE la pragul formei. Pagina DRONES: bandă cu cele 5 forme. Sprite-urile: `d1_0..7` / `df1_0..7` (HORNET) … `d4_*` / `df4_*` (SENTINEL); până vin pozele, codul folosește forma anterioară (`dPre()`).

- v0.17.1 (30 nov): **pozele 72, 73, 74 în joc** (`tools/art10.py`; originale `art/titan1/2/3_walk8.png`): Titan MK-1 / MK-2 / MK-3 merg cu 8 cadre (`mb1_w0..7`, `mb2_w*`, `mb3_w*`) cât timp vin spre erou (`e.x-hx>e.range` sau `B.mode==='advance'`), apoi trec pe idle / charge / fire. Cadrele sunt scalate la mărimea din idle.

- v0.18.0 (30 nov): **pozele 75, 77-85 în joc** (`tools/art11.py`; originale `art/hornet|raptor|phantom|sentinel_hover|fire.png`, `drone_evolve.png`, `core_icon.png`): formele HORNET/RAPTOR/PHANTOM/SENTINEL (`d1..d4_0..7`, `df1..df4_0..7`), mărimea pe formă `DSZ`, gura de foc `DMZ` (laserul pleacă din tun), efect EVOLVE `ev0..7` (în luptă pe dronă + în pagina DRONES), iconița `i_core` lângă cores.
- v0.19.0 (30 nov, cerut de Marius): **skill-uri de DRONĂ** – în același `SK` cu `dr:1`: Ion Barrage, EMP Burst, Seeker Mines, Nano Repair, Guardian Field, Overclock Link. Același summon (`ALLSK`), grade până la **Mythic** (skill-urile eroului rămân max Legendary, `HMAX=4`; șanse 45/30/17/6.2/1.5/0.3). Se echipează DOAR din pagina DRONES: 3 sloturi `S.deq`, AUTO EQUIP pe grad (`S.dautoEq`, `dAutoEquip()`), drona le folosește singură (`dcast`, `B.dsk`). Toți jucătorii primesc Ion Barrage Common. Iconițele și efectele sunt provizorii (iconițe recolorate, efecte Nova/Repair/Shield/Overdrive recolorate) până vin pozele 86-92.

- v0.20.0 (30 nov): **pozele 86-92 în joc** (`tools/art12.py`): iconițe `sk_ion/emp/mines/nano/guard/link`; Ion Barrage = proiectile `io_b*` + scânteie `io_s*`; EMP `em0..7`; Seeker Mines `mn_b*` + explozie `mn_x*`; Nano Repair `nr0..7`; Guardian Field `gf0..7` (construire / buclă / spargere); Overclock Link `lk0..7`.
- v0.20.0 (cerut de Marius): **lada** – rate mai grele (Epic de la Lv 3, Legendary de la Lv 8, Mythic de la Lv 15 foarte rar), max Lv 30 (`CMAX`), cost ×1.5/nivel. **Grade echipament** mai diferite: multiplicatori 1 / 1.6 / 2.6 / 4.2 / 6.8 / 11, bonus crit/viteză crește cu gradul la pătrat. **Erou max Lv 200** (`HLMAX`, XP `30·1.12^(l-1)·(1+0.05l)`). **Dronă max Lv 200**, forme la 1/40/80/120/170, cost `2+floor(lv·0.35)` cores, damage `0.3+0.04·(lv-1)` × formă; cores: +3 stage, +8 boss, +25 Titan. **Valuri cu 2-4 monștri deodată** (`B.pack`, HP ×0.8 pentru cei din spate, bossii singuri); Plasma Nova / Orbital lovesc și grupul (`aoe`).

- v0.20.1 (30 nov): erou +10 % (`hh=147.4*U`), glonțul și flacăra puștii mutate cu el.

- v0.21.0 (30 nov): **PETS** (`tools/art13.py`; originale `art/pet_*.png`): 6 pets `PT` – Robo-Pup (+ATK, mușcă), Volt Cat (+crit, gheare), Hover Owl (+viteză, zboară, rază), Scrap Drake (foc 200 %), Nano Slime (vindecă), Shell Turtle (+HP, blochează o lovitură). Cadre `pt_<id>0..7` (0-3 mers, 4-7 atac), iconițe `pi_<id>` făcute de mine din rama pozei 100 + pet-ul (iconițele lui ChatGPT nu se potriveau). `S.pets`, `S.pet` (1 echipat), `S.petAuto`, `petM()` = grad × nivel ca la skill-uri. Summon pets: 3 tichete / pet (×1, ×10), grade până la Mythic. Toți primesc Robo-Pup Common.
- v0.21.0 (cerut de Marius): pagina HERO are tab-uri **HERO · DRONE · PETS** (`hTabs`, `htWire`). Bara de jos: **EVENTS · SUMMON · HERO (mijloc) · SKILLS · DUNGEONS**. EVENTS și DUNGEONS = ferestre „COMING SOON” (`eventsM`, `dungeonM`), iconițele lor sunt provizorii (n_battle / n_drones) până vine poza 101.

- v0.21.1 (30 nov): poza 101 în joc (`tools/art14.py`, `art/navicons2.png`): iconițele `n_events`, `n_dungeons` în bara de jos.

- v0.22.0 (cerut de Marius): **3 pets în luptă** (`S.peq`, `B.BP`, `syncPets`, `petsFight`, `petsHeal`). Cei din față (`mel`: Pup, Cat, Drake, Turtle) aleargă la monstru, atacă și primesc loviturile (`hitFront`, `frontPet`, monștrii se opresc la ei – `tgtX`); au viață (`petMax` = 50 % HP erou × grad, Turtle ×2), la 0 se retrag 6 s. Owl și Slime stau în spate (Slime vindecă eroul și pets). **Pets fără niveluri**: urcă în grad din dubluri (`petNeed(g)=2(g+1)` copii, +1+grad la fiecare), max Mythic, multiplicator `PG`. **Summon comun** pentru skill-uri erou + dronă + pets (`POOL`), sub fiecare rezultat scrie HERO / DRONE / PET. Summon-ul separat de pets scos.
- Pets idle: codul folosește `pt_<id>_i0..7` dacă există (pozele 102-107), altfel cadrul 0.

- v0.22.1 (30 nov): pets din față pe rânduri diferite (`petLane`: unul jos, unul mai sus, alternativ), distanțați pe x (`86+j*34`), se opresc în fața monstrului; monștrii nu mai pot fi împinși înapoi (`e.minx`).

- v0.22.2 (30 nov): **pozele 102-107 în joc** (`tools/art15.py`, `art/pet_*_idle.png`): idle 8 cadre pentru toți pets (`pt_<id>_i0..7`), scalate la mărimea planșei de mers. Nano Slime puțin mai mare.

- v0.22.3 (30 nov): **fix „freeze” monștri** – cadrul HURT apare max o dată la 0.55 s (`e.hcd`), altfel doar un flash alb scurt (`e.fl`); atacul are prioritate față de HURT; timerele (hurt/aT/hb) scad și pentru monștrii din grup (rămâneau blocați pe HURT după Nova/Orbital); monstrul folosește mersul doar când chiar se mișcă (`e.mv`), altfel stă cu o mică respirație; sunetul de lovitură max o dată la 80 ms (sacada pe telefon).

- v0.22.4 (30 nov): **fără pauză la moartea monstrului** – monstrul mort trece în `B.dying` (animația de moarte separată), următorul din grup devine imediat țintă (erou, dronă, pets continuă). La ultimul monstru din val pets stau pe loc (idle) 0.6 s, apoi pornesc cu eroul. Fix: monștrii nu mai atacă în timp ce merg (`if(!e.mv)`).

- v0.23.0 (30 nov, cerut de Marius): **DUNGEONS** (`DG`, `dungeonM`, `dgStart`, `dgEnd`, `S.dg`). 3 dungeon-uri cu niveluri 1-100: **Crystal Mine** (diamante, `40+15·(L-1)`, fundal Alien Hive), **Crate Vault** (chei de ladă, `12+3·(L-1)`, Industrial Zone), **Ticket Lab** (tichete summon, `2+floor((L-1)/3)`, Neon City). 2 intrări pe zi fiecare, consumate DOAR la victorie; SWEEP = recompensa celui mai bun nivel trecut, instant. Lupta: 3 valuri (ultimul = Warden), 60 s (`DGT`), dificultate = stage `2+(L-1)·3`; fără recompensele de boss din campanie. Moarte / timp expirat = eșec fără intrare consumată. Valul din campanie se păstrează (`cw`). Săgeți ◀ ▶ pentru nivel (până la cel mai bun + 1).
- v0.23.1 (cerut de Marius): pagina DUNGEONS = cele 3 bannere unul sub altul (`dungeonM`, carduri `.dgc` cu nume, recompensă, best Lv, intrări 2/2); apăsat pe banner → pagina dungeon-ului (`dgM(id)`) cu nivel, FIGHT, SWEEP, BACK. După luptă: NEXT LEVEL / TRY AGAIN.
- v0.23.2: **pozele 108, 109, 110 în joc** – bannerele `dg_gem`, `dg_box`, `dg_tk` (`tools/art16.py`, originale `art/dg_*.png`, banda 3:1 de la 47 % din înălțime, 900x300).

- v0.24.0 (cerut de Marius): **tutorial de început** – bula „TAP THE CRATE” deasupra lăzii (`S.tut` 0), apoi „KEEP OPENING” (1); la prima comparație de echipament (fereastra NEW GEAR) explicația verde/roșu + culorile gradelor (2 = gata). **NEW GEAR pentru toți**: diferența pe fiecare stat (Attack/Health, Crit, Speed) cu ▲ verde / ▼ roșu, verdict „BETTER — tap EQUIP” / „WORSE — SELL…”, butonul recomandat pulsează.
- v0.24.0: **deblocare pe rând** (`ULS`, `S.ul`, `UL()`, `lockUI()`, `ulShow()`): DRONE după stage 1-2, SKILLS + SUMMON după 1-5, PETS după 1-10. Blocat = drona nu apare/nu trage, butoanele de skill + AUTO ascunse, SUMMON/SKILLS cu lacăt în bara de jos, tab-urile DRONE/PETS cu lacăt, pets nu luptă și nu dau bonus, summon-ul nu dă pets. La deblocare: fereastra NEW UNLOCK (OPEN duce la pagina respectivă). Salvările vechi (`S.seen`) = totul deblocat, fără tutorial.

- v0.24.1 (Marius: „e ok” pentru 1-2 / 1-5 / 1-10): **DUNGEONS blocat până după stage 1-10** (`ULS.g`), lacăt în bara de jos, NEW UNLOCK cu OPEN → pagina DUNGEONS. Salvările care au trecut deja de 1-10 îl au deblocat.

- Decizie Marius (30 nov): **summon fără garanții** (fără pity, fără minim Rare la ×10) – fiecare element are șansă egală (6 skill-uri erou, 6 dronă, 6 pets după 1-10), gradele 45/30/17/6.2/1.5/0.3 %. De păstrat așa.

- v0.25.0 (cerut de Marius): **EVENTS → DAILY CHECK-IN** (`eventsM`, `checkinM`, `S.ci={d,n}`, `ciR`). Pozele #1-#7 ale lui Marius (`tools/art17.py`; originale `art/ci_*.png`; cardurile aveau carouri desenate – scoase în script, „#1” șters de pe banner): banner `ci_bn`, carduri `ci_card` / `ci_card7`, ștampila `ci_ok`, `ci_gem`, `ci_tk`, butoane `ci_b1` / `ci_b0`. Ciclu de 7 zile, o revendicare pe zi (miezul nopții, ora telefonului), zilele sărite NU resetează ciclul; după ziua 7 începe o săptămână nouă. Recompense: Z1 100 gems, Z2 20 tichete, Z3 150 gems, Z4 25 tichete, Z5 200 gems, Z6 30 tichete, Z7 500 gems + 40 tichete (v0.25.1, Marius: minim 20 tichete). v0.25.3: + chei de ladă (cufere) în fiecare zi: 50, 50, 60, 60, 70, 70, ziua 7 150 (v0.25.4, Marius: minim 50) (`ciR` = [gems, tichete, chei], iconița = lada `c_0`). Punct roșu pe EVENTS când e ceva de luat; la CLAIM: ștampila cade pe card + sunet + toast.

- v0.25.2 (cerut de Marius): **pets din față așezați după mărime** (`petBig`, `petLane`, `petHome`): cel mai mare (Scrap Drake) sus / în spate, cel mai mic jos / în față, ca să se vadă toți. Cu 3 pets în față: 3 rânduri (-30 / -13 / +6) în scară, distanța pe x 44 în luptă / 38 acasă. Se schimbă singur la orice echipare. `__game.sync()` pentru teste.

**Urmează:**
1. Marius încearcă DAILY CHECK-IN și spune dacă recompensele sunt ok.
1. Marius încearcă dungeon-urile: dificultate și recompense (diamante, chei, tichete).
1. Marius spune cum se simte mega bossul (mărime, cât de greu e, recompense) și animațiile noi.
2. Mers 8 cadre și pentru monștrii Lv 2 / Lv 3 (planșe noi, dacă vrea Marius).
3. Muzică de fundal: trebuie un fișier audio.
4. Echilibrul luptei și al summon-ului (șanse, câte tichete se câștigă).
5. Pentru Google Play mai târziu: cheie de semnare nouă + secretele GitHub, cont Play, fișă magazin.

**Lipsesc poze:**
- Nimic obligatoriu.
- Opțional: mers 8 cadre pentru Scrap Bot / Void Crawler Lv 2 și Lv 3, atac monștri cu mai multe cadre (acum 2), boss Warden Lv 2/3, fundaluri diferite pe sector.
- Skill-urile Shock și Surge (dacă rămân în joc) folosesc încă efectele Nova / Overdrive.

## Planșe cerute lui Marius și încă neprimite (cum se taie când vin)
Toate 1536x1024 dacă nu scrie altfel; personaje/iconițe pe verde, efecte pe negru. Prompturile sunt în chatul din 30 nov (numerotate).

- EVENTS are acum DAILY CHECK-IN; de discutat cu Marius ce alte evenimente mai intră.

## Cum continui într-un chat nou
Marius scrie „continuăm Nova Loot”. Claude: atașează repository-ul `mariussima0077-cell/nova-loot` (push), citește `CLAUDE.md` + acest fișier, lucrează în `src/template.html`, construiește cu `python3 src/build.py X.Y.Z`, testează cu `tools/t.py` (scrie capturi; are nevoie de `out/index.html` – vezi calea din script), urcă pe `main`. Pozele noi: copiate în `art/`, tăiate cu un script nou în `tools/` (model: `art4.py`), adăugate în `src/art.json`.

## Fișiere
- `src/template.html` – tot jocul (HTML + CSS + JS), cu `/*ASSETS*/{}` și `__VER__` înlocuite la build.
- `src/art.json` – toate pozele tăiate (data URI). `art/` – originalele lui Marius.
- `tools/art.py`, `art2.py`, `art3.py`, `gear.py` – tăierea pozelor (rulate din folderul cu `art.json`; scot verdele / negrul, taie cadrele).
- `tools/t.py` – test pe telefon simulat (Playwright, 360×760).
- `sw.js`, `version.json`, `manifest.webmanifest`, `icons/`.
