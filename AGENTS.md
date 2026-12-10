# Arbeidsinstruks for Golden Axe Arcade HD

Svar på norsk. Dette er kodebasen og pipelinen for en native Linux- og Windows-HD-utgave av Golden Axe (1989, Sega System 16B).

## Offentlig repo og opphavsrett

- Repoet er offentlig med MIT-lisens. Legg aldri inn ROM-filer, uttrukne Sega-assets, skjermbilder av originalen eller ferdige HD-pakker i `main`.
- Hold spilldata, uttrekk, lokale referanser og bygget tredjepartskode strengt i ignorerte mapper (`roms/`, `dump/`, `hdpack/`, `assets_local/`, `references_local/`, `third_party/`).
- Ikke opprett eller legg ved ekstra opphavs- eller provenance-filer ved uttrekk av spilldata, lyd eller kode. Eksisterende `LICENSE` beholdes urørt.

## Teknisk retning

- **Motor:** Låst FinalBurn Neo (`finalburnneo/FBNeo`) System 16B-kjerne med egen patch i `engine/patches/` og SDL2/OpenGL-renderer i `1280x896` (4x av `320x224`). Ikke start manuell 68000-dekompilering.
- **Live sammenligning:** `F6` skal veksle rent mellom Original 1989 og HD+FX uten forskyvning i posisjon eller hitbokser. Uferdige ressurser faller automatisk tilbake på oppskalert original.
- **Grafikkstil:** Skarp 2x til 3x hi-bit 32-bit arkadepikselkunst som matcher det lokale stilankeret i `references_local/stage1_hd_style_anchor_nanobanana3.jpg` (trofast til originalens silhuett og farger, ikke myk malerisk 4K).

## Streng avgrensning for Fase 1

Fase 1 er kun en gjennomførbarhetstest for **Bane 1 (Stage 1: The Wilderness)** og **kun Ax Battler**:

- Ikke lag grafikk, motorstøtte eller tester for fiender, ridedyr, andre helter eller Bane 2 til 5 før Go/No-Go-kriteriene i [docs/FASE1-BANE1-AXBATTLER.md](docs/FASE1-BANE1-AXBATTLER.md) er bestått og godkjent av Tom.

## Kvalitetsregler for grafikk og effekter

1. **Master-ark før animasjoner:** Lag og få godkjent ett master-ark for hver figur før animasjonsark genereres.
2. **Automatisk mottakskontroll:** Alle genererte sprite-ark skal passere `pipeline/check_spritesheet.py` før bruk:
   - Størrelsesspredning mellom ruter: maks `6 %` (feil over `12 %`).
   - Omriss-overlapp (IoU) mot original: minst `0.65`.
   - Fast fotfeste (bunnlinje) og ekte RGBA-gjennomsiktighet uten hvit eller grå halo.
3. **Lagdelt bakgrunn:** Stage 1-bakgrunn deles i 4 lag (himmel/fjern tåke, baktrær, gåbar hovedbane med steinmur og trerøtter, sparsom forgrunn nederst) uten figurer, våpen eller HUD bakt inn.
4. **Lesbarhet i kamp:** Bevar krystallklar kontaktskygge under føttene på bakken slik at 2.5D Z-dybden alltid er lesbar under dynamisk 2D-lys.
5. **Bloom:** Hold HDR-bloom-terskelen over `1.0` slik at bare magi, ild, lyn og sverdglimt gløder (ikke hud eller lyse klær).

## Dokumentasjon og logg

- `STATUS.md`, `TODO.md` og `DECISIONS.md` er samlede kilder til status, arbeidsliste og vedtak.
- `log.md` fører kronologisk historikk i norsk tid (nyeste nederst). Skriv nøkternt uten emoji og uten tankestreker.
