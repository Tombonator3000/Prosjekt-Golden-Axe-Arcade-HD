# Fase 1: Bane 1 (Stage 1: The Wilderness) + Ax Battler

Denne fasen er en strengt avgrenset gjennomførbarhetstest. Målet er å bevise hele kjeden fra System 16B-dump til spillbar HD+FX-visning i 60 fps før det lages grafikk for fiender eller Bane 2 til 5.

## Steg 1: Motor og uttrekk (Linux først)

1. Klon og lås én kjent commit av `finalburnneo/FBNeo` i `third_party/FBNeo`.
2. Bygg SDL2-målet på Linux og bekreft at brukerens ROM (`roms/goldnaxe.zip` eller `roms/goldnaxeu.zip`) kjører med lyd og styring.
3. Legg inn første krok i System 16B-tegningen (`d_sys16b` / `sys16_gfx`) som fanger opp:
   - `BG0`: hovedbanens tilemap + scroll-koordinater `(scroll_x, scroll_y)`
   - `BG1`: bakgrunnens tilemap + scroll-koordinater `(scroll_x, scroll_y)`
   - `TEXT`: HUD-lag (poeng, `STAGE 1`, liv, magiflasker)
   - Maskinvare-sprite-listen: `sprite_id` / ROM-offset, `(x, y)`, `(width, height)`, `flip_x`, `flip_y`, `palette_id`, `priority`
4. Kjør dump-modus (`GAHD_DUMP_DIR=dump/`) mens Stage 1 spilles gjennom med Ax Battler:
   - Lagre komplett horisontal stripe av `BG0` og `BG1` for Stage 1 som PNG + JSON-metadata.
   - Lagre unike observerte original-sprites for Ax Battler (tomgang, gange, løp, skuldertakling, sverdslag-combo, hoppangrep, magi-aktivering, treff/fall) sortert per animasjon som kontaktark + JSON-metadata med ankerpunkt og fotfeste.

## Steg 2: Grafikk-pipeline (Nano Banana 3 + kontroll)

1. **Ax Battler Master-ark:** Generer med Prompt B i [PROMPTS-NANOBANANA3.md](PROMPTS-NANOBANANA3.md) og få Toms godkjenning før animasjoner bestilles.
2. **Ax Battler Animasjonsark:** Generer ett ark per animasjonsrekke med Prompt C. Hvert ark bruker godkjent master-ark som identitetsanker og uttrukket originalark (4x nearest) som omrissreferanse.
3. **Automatisk mottakskontroll:** Kjør `python3 pipeline/check_spritesheet.py --orig ... --hd ...` på hvert ark. Krav:
   - IoU mot originalens omriss minst `0.65`.
   - Bredde-/høydeforhold innenfor `+/- 6 %` (hard feil over `12 %`) for å unngå pustende eller krympende figur.
   - Stabil bunnlinje/fotfeste og ren RGBA-alfa uten grå eller hvit kant.
4. **Stage 1 bakgrunn:** Del Stage 1-stripa i overlappende utsnitt og generer 4-lags HD-bilder med Prompt A:
   - Lag 1: Fjern tåke og himmel
   - Lag 2: Midtgrunn med døde trær og hengemose
   - Lag 3: Gåbar hovedbane (steinmur, trerøtter, grussti, blader)
   - Lag 4: Sparsom forgrunn nederst (steiner og bregner under ganglinja)
   Sy utsnittene sammen uten synlige vertikale skjøter og snap til konsistent HD-pikselgrid.
5. **Effektteksturer:** Generer normal-maps (`_n.png`) og emissive-masker (`_e.png`) for bakgrunnslag og Ax Battler-ark, og pakk til lokal `hdpack/`.

## Steg 3: HD-renderer og 2D-effekter

1. Tegn på `1280x896` (4x av `320x224`) i SDL2 + OpenGL.
2. Tegn de 4 Stage 1-parallaxlagene låst til System 16B sine scroll-koordinater (Lag 3 følger `BG0` 1:1 slik at kollisjon og gangflate alltid stemmer).
3. Tegn HD Ax Battler på eksakt samme ankerpunkt/fotfeste som originalen, med krystallklar bakkeskygge under føttene for 2.5D Z-dybde.
4. Fiender, objekter og HUD vises midlertidig med oppskalert originalgrafikk (automatisk fallback).
5. Effektpass for Stage 1:
   - Drivende tåkelag mellom Lag 1 og Lag 2.
   - Normal-mappet 2D-lyssetting (kaldt skogslys + varmt dynamisk lys ved jordmagi og sverdtreff).
   - Partikler (støv under føtter, gnister, jordsteiner/glød ved magi).
   - Selektiv HDR-bloom med terskel over `1.0` slik at bare magi og sverdglimt gløder.
6. Koble `F6` til live veksling mellom Original 1989 og HD+FX uten posisjonsforskyvning.

## Steg 4: Go / No-Go-kriterier

Testen er **BESTÅTT** kun hvis Tom i ekte 60 fps spilltesting på Linux bekrefter alle fem punktene:

- [ ] Ax Battler animerer stabilt gjennom gange, løp, angrep, hopp og magi uten flimring i ansikt/rustning eller hopping i størrelse og fotfeste.
- [ ] Stage 1 ruller sømløst uten synlige skjøter, og parallaxlagene glir naturlig uten å forvirre hvor figuren kan gå.
- [ ] 2D-lys, normal-maps, tåke og magi-FX gir et tydelig visuelt løft uten å ødelegge lesbarhet eller bakkeskygge.
- [ ] `F6` bytter rent mellom Original og HD+FX uten forskyvning i posisjon eller hitbokser.
- [ ] Tidsbruk og oppryddingsbehov per sprite-ark er lavt nok til at resten av spillet (Bane 2 til 5 og ~10 figurer) er realistisk å fullføre.
