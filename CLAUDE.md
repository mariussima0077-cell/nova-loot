# Nova Loot – instrucțiuni pentru Claude

Joc idle RPG SF cu ladă (gen „Endless Loot”), al lui Marius. Aceeași strategie de lucru ca la Torque Empire.

- Starea și pașii următori: `NEXT_STEPS.md` (ține-l la zi la fiecare update).
- **Notiță la sfârșitul FIECĂRUI răspuns**: ce am făcut acum, ce urmează, ce poze / iconițe / pagini lipsesc. Aceeași listă și în `NEXT_STEPS.md`.
- Marius vorbește română și lucrează de pe telefon. Jocul e în engleză.
- **Un singur fișier de joc**: `index.html` se construiește din `src/template.html` + `src/art.json` cu `python3 src/build.py <versiune>`. NU edita `index.html` de mână. `build.py` scrie și `version.json`.
- **La fiecare update**: schimbă codul în `src/template.html`, rulează `python3 src/build.py X.Y.Z` (versiune mai mare), testează pe telefon simulat (`tools/t.py`, 360 px lățime), urcă pe `main`. Jucătorii primesc update-ul la pornire (bannerul UPDATE): pagina citește `version.json`, descarcă `index.html` nou, îl pune în cache și repornește.
- Nu reseta salvarea (`localStorage` cheia `novaloot_v1`).
- **Pozele sunt ale lui Marius (ChatGPT)**, originalele în `art/`. Se taie cu `tools/art.py`, `art2.py`, `art3.py`, `gear.py` → `src/art.json` (data URI WebP). Tot ce e desenat din cod trebuie înlocuit cu pozele lui; nu folosi poze din alte surse.
- **Prompturi ChatGPT**: bloc separat de copiat, stilul inclus în FIECARE prompt, numele elementului în prompt, mărimea verificată întâi (px în joc pe telefon de 360 px, ×3; 1024x1024 / 1536x1024 / 1024x1536; 9-slice = ornamente doar la colțuri) și scrisă lângă prompt. Personaje/iconițe pe verde #00FF00, efecte de lumină pe negru #000000. Poza de referință se trimite direct în chat (nu linkuri).
- **Regula lui Marius (30 nov 2026): nu adăugăm nimic nou deocamdată – doar îmbunătățim ce există, pe rând.** Dacă cere el ceva nou, se face.
- Monștrii au Lv 1/2/3 (Sector 1/2/3, apoi ciclu). Echipamentul are 6 grade: ramă + culoare + formă (3 planșe de forme).
- Secretele (chei de semnare, parole) stau doar în Google Drive, niciodată aici (repository public).
