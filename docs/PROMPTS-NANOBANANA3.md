# Nano Banana 3-prompter for Fase 1 (Stage 1 + Ax Battler)

Bruk det lokale stilankeret `references_local/stage1_hd_style_anchor_nanobanana3.jpg` som **Reference Image 1** i alle tre promptene under.

---

## Prompt A: Stage 1 lagdelt rullebakgrunn (uten figurer og HUD)

Bruk med:
- `Reference Image 1`: `references_local/stage1_hd_style_anchor_nanobanana3.jpg` (stilanker)
- `Reference Image 2`: uttrukket originalt `Stage 1`-utsnitt fra System 16B-dumpen

```text
Upgrade this original 1989 Sega System 16B Golden Axe Stage 1 ("The Wilderness") side-scrolling background slice into crisp hi-bit 32-bit arcade pixel art matching the exact art style, palette, bark texture, mossy stones, forest mist, and pixel density of Reference Image 1 (the approved Stage 1 style anchor).

STRICT GAME-ENGINE RULES:
- Match the exact layout, horizon line, walkable dirt path height, stone wall border, tree trunk positions, and gnarled central roots of Reference Image 2 pixel-for-pixel in composition so collision and scrolling stay 100% aligned.
- NO characters, NO enemies, NO corpses, NO weapons, NO UI, NO HUD text, NO magic bar, NO black borders. Background environment only.
- Seamless left and right horizontal edges for side-scrolling stitching.
- Crisp consistent pixel grid (2x-3x hi-bit pixel art density), bold dark warm outlines, rich earthy forest palette (moss greens, weathered bark browns, misty cool lavender-gray fog, dusty autumn dirt with small pebbles and fallen leaves). No painterly blur, no smooth vector lines, no soft airbrushing.

LAYER OUTPUT (separate RGBA layers with clean transparency):
- Layer 1 (Far Mist & Sky): Cool pale lavender-blue forest mist and distant faint tree silhouettes.
- Layer 2 (Midground Trees): Dead twisted tree trunks and hanging moss fading into the mist.
- Layer 3 (Main Playfield): The stone retaining wall with moss and ferns, the gnarled tree roots, and the walkable dirt path with scattered stones and leaves.
- Layer 4 (Foreground Parallax, sparse): A few dark mossy rocks and low ferns along the very bottom edge only (leaving the walkable path completely unobstructed).
```

---

## Prompt B: Ax Battler Master-ark (lages og godkjennes FØRST)

Bruk med:
- `Reference Image 1`: `references_local/stage1_hd_style_anchor_nanobanana3.jpg`
- `Reference Image 2`: 3 til 4 uttrukne originale Ax Battler-sprites

```text
Create a 32-bit hi-bit arcade pixel art character master sheet for Ax Battler from Golden Axe (1989), matching the exact pixel density, shading, dark outlines, proportions, and visual style of Ax Battler in Reference Image 1.

Show 4 clean poses arranged in a single horizontal row on a 100% transparent RGBA background:
1. Front-three-quarter idle combat stance holding his silver broadsword upright.
2. Side profile facing right, mid-stride walking.
3. Action slash pose swinging the broadsword forward.
4. Rear three-quarter view showing hair, broad shoulders, leather straps, blue loincloth, silver bracers, and blue fur-trimmed boots.

STRICT CONSISTENCY RULES:
- Lock every design detail identically across all 4 poses: dark brown shoulder-length hair, heroic muscular barbarian proportions (NOT oversized head, keep exact 1989 arcade head-to-body ratio), steel bracers, blue loincloth, blue leather boots with white fur cuffs, straight steel broadsword with simple crossguard.
- Crisp consistent hi-bit pixel grid, clean hard pixel edges, zero anti-aliasing halo on transparency, zero drop shadows, no background elements.
```

---

## Prompt C: Ax Battler Animasjonsark (kjøres per animasjon)

Bruk med:
- `Reference Image 1`: godkjent Ax Battler Master-ark (fra Prompt B)
- `Reference Image 2`: uttrukket originalt sprite-ark i 4x nearest for én animasjon (for eksempel 4-frame gange eller 4-frame sverdslag)

```text
Upgrade every frame in this original Golden Axe Ax Battler sprite sheet (Reference Image 2) into crisp hi-bit 32-bit arcade pixel art using the exact character design, colors, armor, face, sword, and pixel density from the approved Ax Battler Master Sheet (Reference Image 1).

STRICT ANIMATION & ENGINE RULES:
- Preserve the EXACT grid layout, frame count, pose, limb angles, sword angle, silhouette bounding box, and foot ground-line of every frame in Reference Image 2.
- Keep character height, head size, muscle mass, bracers, blue boots with white fur cuffs, and sword length 100% identical across all frames — zero proportion drift, zero flickering details.
- Output on a 100% transparent RGBA background with crisp hard pixel edges, no soft glow, no semi-transparent halo, no ground shadow baked in (ground shadow is rendered separately by the engine).
- Crisp consistent pixel grid (hi-bit 2x-3x pixel art), strong dark outlines, classic 1989 arcade readability.
```

---

## Anbefalt arbeidsrekkefølge

1. Generer og godkjenn **Ax Battler Master-ark** (Prompt B).
2. Test **Prompt C** på ett 4-ruters gå-ark for Ax Battler og kontroller med `pipeline/check_spritesheet.py`.
3. Generer resten av Ax Battler-animasjonene + Stage 1-segmentene (Prompt A) når gå-testen sitter stabilt.
