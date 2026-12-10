# TODO (Fase 1: Bane 1 + Ax Battler)

## Steg 1: Motor og uttrekk (Linux først)

- [ ] Installer Linux-byggpakker (`build-essential`, `libsdl2-dev`, `libsdl2-image-dev`, `libgl1-mesa-dev`, `zlib1g-dev`, `nasm`) og opprett `.venv` med `pillow` og `numpy`.
- [ ] Plasser brukerens System 16B Golden Axe ROM i `roms/` og verifiser sjekksum mot låst FBNeo-driver.
- [ ] Klon og lås én commit av `finalburnneo/FBNeo` i `third_party/FBNeo`, bygg native SDL2-utgave på Linux og bekreft spillbar original med lyd og kontroll.
- [ ] Skriv første motorpatch i `engine/patches/` som eksponerer `BG0`, `BG1`, `TEXT` og maskinvare-sprites med dump-modus (`GAHD_DUMP_DIR`).
- [ ] Dump komplett horisontal Stage 1-bakgrunn (`BG0` og `BG1`) og alle observerte Ax Battler-sprites med JSON-metadata.

## Steg 2: Grafikk-pipeline (Nano Banana 3 + kontroll)

- [ ] Generer og få Toms godkjenning på Ax Battler Master-ark (`Prompt B` i `docs/PROMPTS-NANOBANANA3.md`).
- [ ] Generer Ax Battler-animasjonsark (`Prompt C`) for tomgang, gange, løp, skuldertakling, sverdcombo, hoppangrep, magi og treff/fall.
- [ ] Kjør `pipeline/check_spritesheet.py` på alle genererte ark (IoU >= 0.65, størrelsesspredning <= 6 %, stabilt fotfeste) og normaliser pikselgrid.
- [ ] Del Stage 1-bakgrunnen i overlappende utsnitt, generer 4-lags HD-bilder (`Prompt A`), sy sammen horisontalt uten synlige skjøter og normaliser pikselgrid.
- [ ] Generer normal-maps (`_n.png`) og emissive-masker (`_e.png`) for Stage 1-lagene og Ax Battler-arkene, og bygg lokal pakke i `hdpack/`.

## Steg 3: HD-renderer og 2D-effekter

- [ ] Tegn 4 HD-parallaxlag for Stage 1 låst til System 16B scroll-koordinater i `1280x896` (4x).
- [ ] Tegn HD Ax Battler på eksakt ankerpunkt/fotfeste med bevart bakkeskygge; behold original fallback for fiender og øvrige elementer.
- [ ] Legg til drivende tåkelag, normal-mappet 2D-lyssetting, partikler og HDR-bloom (terskel > 1.0) på jordmagi og sverdglimt.
- [ ] Koble `F6` til øyeblikkelig bytte mellom Original 1989 og HD+FX uten posisjonsforskyvning.

## Steg 4: Go / No-Go-spilltest

- [ ] Tom tester Stage 1 + Ax Battler i ekte 60 fps på Linux-skjerm mot alle Go/No-Go-kriteriene i `docs/FASE1-BANE1-AXBATTLER.md`.
- [ ] Mål tidsbruk og oppryddingsbehov per sprite-ark før eventuell utvidelse til fiender og Bane 2 til 5.
