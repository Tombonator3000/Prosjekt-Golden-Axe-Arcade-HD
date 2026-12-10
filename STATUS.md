# Status

Sist oppdatert: 2026-12-10 kl. 14:26 (norsk tid)

## Gjeldende fase

Fase 0 (repo-oppsett og dokumentasjon) er ferdig. Prosjektet er klart til å starte **Fase 1 Steg 1 (motor og uttrekk for Stage 1 + Ax Battler)**.

## På plass

- Offentlig repo strukturert med `AGENTS.md`, `README.md`, `TODO.md`, `DECISIONS.md`, `log.md`, `docs/`, `engine/` og `pipeline/`.
- `.gitignore` sperrer `roms/`, `dump/`, `hdpack/`, `assets_local/`, `references_local/` og `third_party/`.
- Lokalt stilanker (`references_local/stage1_hd_style_anchor_nanobanana3.jpg`) og originalreferanse (`references_local/stage1_original_ref.jpg`) lagt inn lokalt utenfor Git.
- Mottakskontroll-skript for sprite-ark (`pipeline/check_spritesheet.py`) opprettet.
- Ferdige Nano Banana 3-prompter for Stage 1 og Ax Battler samlet i `docs/PROMPTS-NANOBANANA3.md`.

## Blokkeringer før Steg 1 kan kjøres lokalt

1. **Systempakker og kompilator mangler på maskinen (Ubuntu 26.04):**
   - `gcc`, `g++`, `make`, `nasm` og utviklingspakker for `sdl2`, `gl` og `zlib` er ikke installert ennå.
   - Python-modulene `numpy` (og et lokalt `.venv`) mangler for full bildeanalyse i `pipeline/check_spritesheet.py`.
2. **Lokal arkade-ROM mangler sti:**
   - Trenger brukerens lokale sti til lovlig System 16B Golden Axe ROM (`goldnaxe.zip` / `goldnaxeu.zip`) plassert i `roms/`.
