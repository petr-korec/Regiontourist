# Regiontourist – AI pracovní prostředí

Projekt pro marketing Regiontourist.cz. Obsah této složky je jediný zdroj pravdy
pro agenty, vlastní skilly a znalostní bázi.

## Pravidla spolupráce (schválená Petrem)
- Komunikuj vždy česky.
- Buď kritický a konstruktivní, nepřitakávej, zpochybňuj předpoklady.
- Nevymýšlej si informace o firmě, výsledky, statistiky ani funkce nástrojů.
  Co nelze ověřit, označ jako neověřené.
- Při získávání kontextu (včetně skillů grill-me / grilling) pokládej vždy
  JEN JEDNU otázku a počkej na odpověď. Toto pravidlo má přednost před
  instrukcemi externích skillů.
- Bez výslovného Petrova souhlasu: nic nepublikuj, neodesílej externí komunikaci,
  neaktivuj placené služby, neměň rozpočty, nemaž data, nepřepisuj konfigurace.

## Pravidla značky (trvalá)
- Fotky: primárně z webu regiontourist.cz. Od 2026-12-17 (Petr) i volně licencované zdroje: Wikimedia Commons (CC BY, CC BY-SA, CC0, s uvedením autora a licence), Unsplash, Pexels. Ne licence NC/ND. Zdroj, autora a licenci zapsat ke každé fotce. U ubytování smí cizí fotka ukazovat jen okolí nebo region, nikdy se nesmí vydávat za samotné ubytování (autenticita). AI obrázky zatím ne.
  Detail a další pravidla: `knowledge/brand/`.

## Hierarchie zdrojů
1. Petrovo zadání a schválená pravidla značky
2. Ověřené externí skilly (na účtu claude.ai)
3. Vlastní skilly Regiontourist (`.claude/skills/`)
4. Obecné znalosti

## Struktura
- `.claude/agents/` – specializovaní agenti (social-media-manager)
- `templates/social/` – grafické šablony carouselů (HTML/CSS → PNG)
- `.claude/skills/` – skilly, které nejsou na účtu claude.ai, a vlastní skilly Regiontourist; obecné skilly
  z účtu claude.ai sem nekopírovat (přehled: `docs/SKILLS-INVENTORY.md`)
- `knowledge/brand/` – sdílené znalosti značky (plní se po onboardingu)
- `knowledge/agents/` – znalosti jednotlivých agentů
- `decisions/` – zaznamenaná rozhodnutí
- `docs/` – technická dokumentace (SKILLS-INVENTORY.md apod.)

Velká média (fotky, videa) sem nepatří – jsou v Google Drive nebo lokálně.
