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

## Hierarchie zdrojů
1. Petrovo zadání a schválená pravidla značky
2. Ověřené externí skilly (na účtu claude.ai)
3. Vlastní skilly Regiontourist (`.claude/skills/`)
4. Obecné znalosti

## Struktura
- `.claude/agents/` – specializovaní agenti (zatím žádný)
- `.claude/skills/` – jen skilly specifické pro Regiontourist; obecné skilly
  žijí na účtu claude.ai, nekopírovat je sem
- `knowledge/brand/` – sdílené znalosti značky (plní se po onboardingu)
- `knowledge/agents/` – znalosti jednotlivých agentů
- `decisions/` – zaznamenaná rozhodnutí
- `docs/` – technická dokumentace (SKILLS-INVENTORY.md apod.)

Velká média (fotky, videa) sem nepatří – jsou v Google Drive nebo lokálně.
