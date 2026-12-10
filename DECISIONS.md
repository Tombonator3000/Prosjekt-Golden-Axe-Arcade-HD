# Arkitektur- og prosjektvedtak

## 1. System 16B-kjerne med HD-krok i stedet for manuell dekompilering
- Dato: 2026-12-10
- Vedtak: Vi kjører den uendrede arkade-ROM-en i en låst FinalBurn Neo (`FBNeo`) System 16B-kjerne og erstatter uttegningen av `BG0`, `BG1`, `TEXT` og maskinvare-sprites i en egen SDL2/OpenGL-renderer (DigHD-modellen).
- Begrunnelse: Gir 100 % autentisk spillogikk, AI, hitbokser og lyd fra dag én, samt automatisk fallback til originalgrafikk, i stedet for måneder eller år med manuell 68000-assembly-dekompilering.

## 2. 4x internt lerret (1280x896) med 2x til 3x hi-bit arkadestil
- Dato: 2026-12-10
- Vedtak: Rendereren bruker 4x skala av System 16B sin `320x224`-oppløsning (`1280x896`), med skarp hi-bit pikselkunst basert på stilankeret i `references_local/stage1_hd_style_anchor_nanobanana3.jpg`.
- Begrunnelse: Bevarer originalens silhuetter, proporsjoner og hitboks-lesbarhet, samtidig som det gir plass til skarpere pikseldetaljer, normal-maps og moderne 2D-lys.

## 3. Fire-lags parallax for Stage 1-bakgrunn
- Dato: 2026-12-10
- Vedtak: Hver bakgrunnsstripe genereres i fire adskilte RGBA-lag (fjern tåke/himmel, baktrær, gåbar hovedbane med steinmur og røtter, samt sparsom forgrunn nederst).
- Begrunnelse: Gir tydelig 2.5D-dybde og lar effekter som drivende tåke og ulik scroll-hastighet legges direkte mellom lagene uten å forstyrre den gåbare flata.

## 4. Streng pilotavgrensning: Bane 1 + kun Ax Battler
- Dato: 2026-12-10
- Vedtak: Fase 1 produserer utelukkende Stage 1 (The Wilderness) og én figur (Ax Battler). Fiender, ridedyr og Bane 2 til 5 står på original fallback til testen er godkjent.
- Begrunnelse: Avklarer den største risikoen (animasjonskonsistens og pikselrutenett på sprite-ark fra Nano Banana 3) raskt og målbart før større grafikkproduksjon.

## 5. Ren deling mellom offentlig kode og lokale spilldata
- Dato: 2026-12-10
- Vedtak: Offentlig Git-repo inneholder bare egen kode, motorpatcher, skript og dokumentasjon. ROM-er, uttrukne originaler, referansebilder og genererte HD-pakker lagres kun i ignorerte mapper lokalt.
- Begrunnelse: Respekterer opphavsretten til Sega og holder MIT-repoet rent.
