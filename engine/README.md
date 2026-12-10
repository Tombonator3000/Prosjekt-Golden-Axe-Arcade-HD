# Motor: FinalBurn Neo (System 16B) + HD/FX-renderer

Denne mappen holder patcher og egen rendererkode som kobles på en låst commit av `finalburnneo/FBNeo` i `third_party/FBNeo` (ignorert i Git).

## Planlagt struktur

- `engine/patches/`: git-patcher mot låst FBNeo-commit for System 16B-kroker og dump-modus.
- `engine/renderer/`: OpenGL/SDL2 4x renderer (`1280x896`), parallax-lag, normal-mappet 2D-lys, partikler og selektiv HDR-bloom.

## Planlagte miljøvariabler

- `GAHD_ROM`: sti til lokal Golden Axe System 16B ROM (for eksempel `roms/goldnaxe.zip`).
- `GAHD_DUMP_DIR`: målmappe for uttrekk av `BG0`/`BG1`-tilemaps og observerte sprites med JSON-metadata (for eksempel `dump/`).
- `GAHD_HDPACK_DIR`: sti til lokal HD-pakke (`hdpack/`).
- `F6`: hurtigtast i spillet for øyeblikkelig veksling mellom Original 1989 og HD+FX.

## Bygg på Ubuntu / Linux

Forutsetter `build-essential`, `libsdl2-dev`, `libsdl2-image-dev`, `libgl1-mesa-dev`, `zlib1g-dev` og `nasm`:

```bash
git clone https://github.com/finalburnneo/FBNeo.git third_party/FBNeo
# (Steg 1 vil låse konkret commit og legge til make/cmake-skript her)
```

Windows-bygg (MinGW-w64 / MSVC + SDL2) settes opp etter at Fase 1-testen er godkjent på Linux.
