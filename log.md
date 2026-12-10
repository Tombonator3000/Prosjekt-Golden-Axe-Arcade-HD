# Logg

## 2026-12-10 14:26 (CET)
- Klonet `Tombonator3000/Prosjekt-Golden-Axe-Arcade-HD` lokalt til `/home/tom/Prosjekt-Golden-Axe-Arcade-HD`.
- La inn `.gitignore` for lokale ROM-er, uttrekk, HD-pakker, tredjepartskode og referansebilder.
- Kopierte originalreferanse og godkjent Nano Banana 3-stilanker for Stage 1 inn i ignorert `references_local/`.
- Opprettet grunndokumentasjon (`README.md`, `AGENTS.md`, `STATUS.md`, `TODO.md`, `DECISIONS.md`), Fase 1-plan (`docs/FASE1-BANE1-AXBATTLER.md`), Nano Banana 3-prompter (`docs/PROMPTS-NANOBANANA3.md`), motorskisse (`engine/README.md`) og første versjon av mottakskontroll (`pipeline/check_spritesheet.py`).
- Kontrollerte lokalt byggmiljø (Ubuntu 26.04): `gcc`/`g++`/`make`/`nasm`, `sdl2`/`gl`/`zlib` dev-pakker og Python `numpy` mangler ennå på maskinen.
