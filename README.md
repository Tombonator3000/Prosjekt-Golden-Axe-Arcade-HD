# Golden Axe Arcade HD

Native Linux- og Windows-utgave av arkadespillet **Golden Axe** (1989, Sega System 16B) med 4x HD-pikselkunst (2x til 3x hi-bit arkadestil via Nano Banana 3) og moderne 2D-effekter.

## Juridisk merknad og opphavsrett

Dette offentlige repoet inneholder bare kildekode, motorpatcher, verktøy og dokumentasjon (MIT-lisens, se [LICENSE](LICENSE)).

- Ingen Sega ROM-filer, uttrukne originalbilder, lydfiler, referansebilder eller ferdige HD-pakker skal legges i Git.
- Brukeren må selv stille med en lovlig anskaffet System 16B-ROM lokalt i `roms/` (for eksempel `roms/goldnaxe.zip` eller `roms/goldnaxeu.zip`).
- Mapper som `roms/`, `dump/`, `hdpack/`, `assets_local/`, `references_local/` og `third_party/` er ignorert i `.gitignore`.

## Arkitekturoversikt

Prosjektet bygger på samme grunnmodell som `Tombonator3000/Dig-HD-Remake`:

1. **Kjerne under panseret:** En låst commit av FinalBurn Neo (`finalburnneo/FBNeo`) sin Sega System 16B-driver i `third_party/FBNeo` (lokalt klonet, ikke i Git) kjører original-ROM-en uendret. Dermed bevares spillogikk, hitbokser, AI og FM/PCM-lyd 100 % autentisk uten manuell 68000-dekompilering.
2. **Motorpatch og HD+FX-renderer:** Egen patch i `engine/patches/` avskjærer System 16B sine bakgrunnslag (`BG0`, `BG1`, `TEXT`) og maskinvare-sprite-listen, og tegner dem gjennom en moderne SDL2/OpenGL-renderer på et 4x internt lerret (`1280x896` fra `320x224`).
3. **Effekter:** Auto-genererte normal-maps (`_n.png`) og emissive-masker (`_e.png`) gir dynamisk 2D-lyssetting (magi, ild, fakler, sverdglimt), drivende tåkelag, partikler og selektiv HDR-bloom (terskel over `1.0`).
4. **Fallback og sammenligning:** Hurtigtasten `F6` veksler øyeblikkelig mellom Original 1989 og HD+FX. Alt som ikke har HD-grafikk ennå faller automatisk tilbake på oppskalert original.

## Gjeldende fase: Fase 1 (gjennomførbarhetstest)

Før hele spillet produseres, er Fase 1 strengt avgrenset til **Bane 1 (Stage 1: The Wilderness)** og **kun Ax Battler**. Fiender og øvrige figurer vises midlertidig med originalgrafikk som fallback. Se [STATUS.md](STATUS.md), [TODO.md](TODO.md) og [docs/FASE1-BANE1-AXBATTLER.md](docs/FASE1-BANE1-AXBATTLER.md).

## Lokale avhengigheter (Ubuntu / Linux)

```bash
sudo apt update
sudo apt install -y build-essential libsdl2-dev libsdl2-image-dev libgl1-mesa-dev zlib1g-dev nasm python3-venv
python3 -m venv .venv
source .venv/bin/activate
pip install pillow numpy
```
