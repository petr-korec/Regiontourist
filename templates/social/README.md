# Šablony pro sociální sítě (HTML/CSS → PNG)

Carousely 1080×1350 (IG/FB 4:5). Petr 2026-12-17 vybral **variantu B** (viz decisions/2026-12-17-sablona.md). Varianty:
- **A – Editorial** (`variant-a.css`): patkové písmo Gloock, titulek na středu, klidný přechod.
- **B – Výrazný** (`variant-b.css`): Bricolage Grotesque Bold, bílé štítky za titulkem, akcent v barvě značky.

Barvy značky: magenta `#9D2B80` (web, logo.svg), tisková `#BC1B82`, grafit `#424243`. Logo: `assets/logo.svg` z regiontourist.cz, `logo-white.svg` je bílá verze.
Písma: OFL licence (soubory `fonts/*-OFL.txt`), obsahují českou diakritiku (ověřeno fontTools).

## Použití
1. Stáhnout fotky **jen z regiontourist.cz** (pravidlo značky) do dočasné složky – do repa fotky nepatří.
2. Upravit spec (viz `examples/`), `PHOTOS_DIR` nahradit absolutní cestou.
3. `python3 render.py spec.json out_dir` → `slide-N.png` (Playwright, Chromium).

Typy slidů: `cover` (kicker, title s HTML `<br>`/`<em>`/`<span>`, sub), `place` (num, title, loc, facts), `cta` (title, sub, link). `focus` = background-position fotky.

## Kontrola kvality
Prohlédnout každý PNG: čitelnost titulku na fotce, diakritika, ořez (důležitý objekt ve fotce), logo nepřekryté, fakta podle zdrojové stránky.
Fotky na webu mají šířku jen ~1200 px – na šířku 1080 se u fotek na šířku ořezává a mírně zvětšuje; vybírat fotky na výšku nebo s hlavním motivem uprostřed.
