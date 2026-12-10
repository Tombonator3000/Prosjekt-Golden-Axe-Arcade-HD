# Grafikk-pipeline

Pipelinen tar imot dump fra System 16B-motoren, forbereder jobber for Nano Banana 3, kontrollerer leverte sprite-ark og bygger lokal HD-pakke i `hdpack/`.

## Steg for steg

1. **Uttrekk:** Motor i dump-modus skriver `dump/stage1/` og `dump/sprites/ax_battler/` med original PNG og JSON-metadata.
2. **Jobbforberedelse:** Original-spriteark skaleres 4x med `nearest` og legges ved Prompt B/C fra [docs/PROMPTS-NANOBANANA3.md](../docs/PROMPTS-NANOBANANA3.md).
3. **Mottakskontroll (`check_spritesheet.py`):**
   ```bash
   python3 pipeline/check_spritesheet.py \
     --orig dump/sprites/ax_battler/walk_orig_1x.png \
     --hd assets_local/ax_battler/walk_hd_4x.png \
     --cols 4 --rows 1 --scale 4
   ```
   Kontrollerer rute for rute at:
   - Bredde-/høyde-skalering holder seg innenfor `+/- 6 %` (hard feil over `12 %`).
   - Omriss-overlapp (IoU) mot oppskalert original er minst `0.65`.
   - Bunnlinje (fotfeste) ikke hopper mellom rutene.
4. **Normalisering og effekter:** Pikselgrid-snapping, horisontal sying av Stage 1-lag og generering av normal-maps (`_n.png`) og emissive-masker (`_e.png`) før pakking til `hdpack/`.
