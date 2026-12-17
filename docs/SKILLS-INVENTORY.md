# SKILLS-INVENTORY – Regiontourist

Poslední kontrola: 2026-12-17

Legenda umístění:
- **Projekt** = `.claude/skills/` v tomto repozitáři. Načte se, když Claude Code běží v této složce (Mac nebo cloudový thread s repozitářem).
- **Účet** = skilly nahrané na účtu claude.ai (Nastavení → Capabilities → Skills). Dostupné v claude.ai a v cloudových threadech. Zda je vidí i lokální Claude Code na Macu: neověřeno.

Pravidlo: obecné skilly, které už jsou na účtu, se do projektu nekopírují. Projekt obsahuje jen to, co na účtu chybí, a vlastní skilly Regiontourist.

## Projektové skilly (nainstalováno 2026-12-17)

| Skill | Zdroj | Verze / commit | Účel | Agenti | Spuštění | Závislosti a náklady |
|---|---|---|---|---|---|---|
| grill-me | mattpocock/skills (MIT) | 61703f8 | Vstupní bod rozhovoru, jen volá `grilling` | Všichni | Pouze ručně `/grill-me` | Žádné |
| grilling | mattpocock/skills (MIT) | 61703f8 | Hloubkový rozhovor, prověřování předpokladů | Všichni | Automaticky nebo `/grilling` | Spouští subagenty (spotřeba limitů). Originál klade víc otázek najednou, **CLAUDE.md to přebíjí na jednu otázku** |
| social | coreyhaines31/marketingskills (MIT) | 2.7.1 @ 913b902 | Organický obsah na sítě, formáty, kalendáře, listening | Social Media Manager | Automaticky | Žádné |
| product-marketing | coreyhaines31/marketingskills (MIT) | 2.4.0 @ 913b902 | Sdílený kontextový soubor značky, ze kterého čtou ostatní Coreyho skilly | Všichni | Automaticky | Obsah až po onboardingu |
| marketing-ideas | coreyhaines31/marketingskills (MIT) | 2.0.5 @ 913b902 | Zásobník marketingových nápadů | Social Media, Content | Automaticky | Žádné |
| competitor-profiling | coreyhaines31/marketingskills (MIT) | 2.1.9 @ 913b902 | Datované profily konkurence, fakta oddělená od dohadů | Všichni | Automaticky | Žádné |
| competitors | coreyhaines31/marketingskills (MIT) | 2.3.4 @ 913b902 | Srovnávací stránky „X vs Y“ | SEO, Content | Automaticky | Žádné. Částečně se překrývá s competitor-profiling |
| analytics | coreyhaines31/marketingskills (MIT) | 2.3.2 @ 913b902 | Měření, GA4, UTM, tracking plán | Social Media, Analytics | Automaticky | Pro práci s daty bude potřeba GA4 přístup (fáze 5) |
| emails | coreyhaines31/marketingskills (MIT) | 2.2.4 @ 913b902 | E-mail marketing a sekvence | Zatím nikdo | Automaticky | Žádné |
| programmatic-seo | coreyhaines31/marketingskills (MIT) | 2.1.3 @ 913b902 | Stránky ve velkém (např. lokality × typ ubytování) | SEO | Automaticky | Žádné |
| link-building | coreyhaines31/marketingskills (MIT) | 1.1.0 @ 913b902 | Linkbuilding | Linkbuilding Specialist | Automaticky | Žádné |
| image | coreyhaines31/marketingskills (MIT) | 2.1.0 @ 913b902 | Volba přístupu k obrázkům (design vs. generování vs. foto) | Social Media | Automaticky | Zmiňuje placená API (OpenAI, Gemini, FLUX). Nic se nespouští bez souhlasu |
| video | coreyhaines31/marketingskills (MIT) | 2.4.9 @ 913b902 | Volba přístupu k videu, včetně Remotion | Social Media | Automaticky | Zmiňuje placené nástroje (HeyGen, Runway, Kling) |
| canvas-design | anthropics/skills (Apache 2.0) | c82f95b | Statické grafiky do PNG/PDF, včetně fontů | Social Media | Automaticky | Žádné |
| mcp-builder | anthropics/skills (Apache 2.0) | c82f95b | Stavba vlastních MCP serverů | Automation | Automaticky | Evaluační skript potřebuje Python a Anthropic API klíč (placené API) |

Validace: všech 15 prošlo validátorem skill-creatoru. grill-me hlásí klíč `disable-model-invocation`, který validátor neuznává. Claude Code ho podporuje, jde o záměr autora.

## Skilly na účtu claude.ai

| Skill | Zdroj | Verze | Stav |
|---|---|---|---|
| copywriting | Corey Haines | 2.3.2 | 🔄 aktuální 2.4.1 |
| copy-editing | Corey Haines | 2.2.1 | 🔄 aktuální 2.2.5 |
| content-strategy | Corey Haines | 2.1.5 | 🔄 aktuální 2.1.9 |
| marketing-psychology | Corey Haines | 2.0.0 | 🔄 aktuální 2.0.3 |
| seo-audit | Corey Haines | 2.2.2 | 🔄 aktuální 2.3.1 |
| ai-seo | Corey Haines | 2.12.0 | 🔄 aktuální 2.14.2 |
| schema | Corey Haines | 2.0.2 | 🔄 aktuální 2.0.5 |
| site-architecture | Corey Haines | 2.1.0 | 🔄 aktuální 2.1.3 |
| cro | Corey Haines | 2.0.3 | 🔄 aktuální 2.2.1 |
| cold-email | Corey Haines | 2.2.1 | 🔄 aktuální 2.3.2, pro projekt málo relevantní |
| skill-creator, pdf, docx, pptx, xlsx | Anthropic | vestavěné | ✅ |
| frontend-design | Anthropic (plugin) | plugin | ✅ |
| ui-ux-pro-max | neověřeno | neověřeno | ✅ funguje, původ ❓ |

Všechny Coreyho skilly na účtu jsou originály bez vlastních úprav. Aktualizaci musí udělat Petr v claude.ai.

## Prověřeno a nenainstalováno

| Položka | Důvod | Co dál |
|---|---|---|
| web-artifacts-builder (Anthropic) | Slouží ke stavbě React aplikací jako claude.ai artefaktů. Pro grafiku na sítě nepřináší nic navíc oproti canvas-design a HTML/Playwright. Skript při spuštění globálně instaluje pnpm | Doplnit, až bude potřeba interaktivní webový výstup |
| brand-guidelines (Anthropic) | Jen vzor struktury pro vlastní brand skill | Použít ve fázi 10 |
| Marketing plugin (Anthropic, v1.2.0) | 8 skillů, většina se překrývá s Coreyho skilly. Přínosné jsou brand-review, campaign-plan, performance-report | Rozhodnutí Petra: celý plugin, nebo nic |
| humanizer (blader, v5.0.0, MIT) | Pravidla jen pro angličtinu. Coreyho copywriting a copy-editing už mají pravidla proti AI frázím | Podklad pro vlastní český skill |
| last30days (mvanhorn, v4.10.0, MIT) | Python engine, nabízí čtení cookies prohlížeče, Instagram a TikTok jen přes placený ScrapeCreators, české diskuse skoro nepokrývá | Rozhodnutí Petra |
| Remotion skills (v4.0.550) | Licence zdarma jen do 3 lidí ve firmě (neověřeno), render na Macu s procesorem Intel | Instalovat ve fázi grafiky |
| ad-creative (Corey Haines) | Pro placené reklamy, zatím mimo rozsah | Až budou kampaně |
| Ostatní Coreyho skilly (ads, aso, paywalls, revops, sales-enablement…) | Pro Regiontourist nerelevantní nebo předčasné | — |
| Ostatní skilly Matta Pococka | Většinou pro vývoj softwaru. Případně `handoff` (předávání práce mezi sezeními) | Na vyžádání |
