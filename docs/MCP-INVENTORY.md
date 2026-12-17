# MCP-INVENTORY – integrace Regiontourist

Poslední kontrola: 2026-12-17. Ceny jsou z webů poskytovatelů k tomuto datu (USD bez DPH, pokud není uvedeno jinak). Nic z toho zatím není připojené, pokud to není výslovně uvedeno.

Legenda nákladů:
- **Pro** = v ceně předplatného Claude Pro
- **Zdarma** = bezplatný tarif třetí strany
- **Placené** = samostatně účtovaná služba

## Už připojené

| Integrace | Stav | Využití pro Regiontourist |
|---|---|---|
| Google Drive | ✅ připojeno | Úložiště fotek, podkladů a exportů |
| Gmail | ✅ připojeno | Zatím bez konkrétního využití |
| GitHub | ✅ repozitář připojen | Zdroj pravdy projektu |
| Fakturoid, 21st.dev | ✅ připojeno | Pro tento projekt nerelevantní |

## Hodnocení kandidátů

| Integrace | Dostupnost v Claude | Cena | Přínos | Náročnost | Doporučení |
|---|---|---|---|---|---|
| Google Sheets | Konektor v adresáři | Pro | Obsahový kalendář, reporty, evidence příspěvků | Kliknutí | ✅ připojit teď |
| Google Docs | Konektor v adresáři | Pro | Sdílené texty ke schválení | Kliknutí | Volitelné |
| Google Calendar | Konektor v adresáři | Pro | Sezónní plánování, termíny | Kliknutí | Volitelné |
| Slack | Konektor v adresáři | Pro | Jen pokud ho firma používá | Kliknutí | ❓ podle onboardingu |
| Canva | Konektor v adresáři, funguje i s Canva Free | Zdarma | Hledání a úprava návrhů, tvorba návrhů z Clauda | Kliknutí | ✅ připojit, ale není to šablonovací motor: Autofill a Brand Templates jsou jen v Canva Enterprise, Resize jen v placených plánech |
| Figma | Konektor v adresáři | Zdarma / placené | Čtení návrhů pro vývoj | Kliknutí | ❌ pro sociální sítě zbytečné, pokud grafik Figmu nepoužívá |
| Metricool | Konektor v adresáři. MCP je i ve Free plánu | Free: 1 značka, 20 příspěvků/měs., analytika 30 dní. Starter od 20 $/měs. (roční platba) nebo 25 $/měs., neomezené publikování a historie | Plánování IG a FB, příspěvky ke schválení (`createScheduledPostForReview`), analytika | Kliknutí + připojení IG/FB účtů | ✅ hlavní kandidát na publishing a analytiku sítí |
| Buffer | Konektor v adresáři | Free: 3 kanály, 10 naplánovaných příspěvků na kanál, analytika 30 dní, API. Essentials od 6 $/kanál/měs. | Plánování | Kliknutí | 🔁 alternativa k Metricoolu, slabší analytika |
| Google Analytics 4 | Oficiální MCP od Googlu (`analytics-mcp`), jen čtení, běží lokálně | Zdarma (Google Cloud projekt, API kvóty) | Návštěvnost a konverze ze sítí, UTM | Vyšší: Python, Google Cloud projekt, gcloud přihlášení. Jen na Macu | ✅ ve fázi analytiky, provedu tě krok za krokem |
| Google Search Console | Žádný oficiální konektor nenalezen ❓ | Zprostředkovatelé jsou placení | SEO agent | — | Odložit na SEO agenta |
| Windsor.ai | Konektor i plugin v adresáři | Forever Free: 1 zdroj, 1 účet, **bez MCP**. Basic 19 $/měs. (roční), MCP od Basic | GA4 + Search Console + IG + FB v jednom | Kliknutí | Záložní varianta, pokud lokální GA4 MCP bude moc složité |
| Supermetrics, Adspirer, Opus Growth | Konektory v adresáři | Placené | Hlavně placená reklama | Kliknutí | ❌ zatím ne |
| Ahrefs | Konektor v adresáři | MCP od plánu Lite **129 $/měs.**, spotřebovává API jednotky. Ahrefs Free MCP nemá | SEO a linkbuilding | Kliknutí | ❌ zatím ne. Rozhodnout s Linkbuilding agentem. Máš Screaming Frog ❓ |
| Meta Graph API (FB, IG) přímo | Bez konektoru, vlastní MCP nebo skripty | API zdarma | Plná kontrola | Vysoká: Meta developer aplikace, tokeny, review oprávnění, business účty | ❌ teď ne, Metricool to řeší jednodušeji |
| YouTube Data API | Bez konektoru | Zdarma s kvótou | Jen pokud bude YouTube kanál | Střední | ❓ podle onboardingu |
| Playwright | Lokálně (npm) a v cloudu už je | Zdarma | Render HTML šablon do PNG/JPG, screenshoty webu | Nízká | ✅ jádro grafické linky |
| Sharp | npm knihovna | Zdarma | Ořezy, konverze, komprese fotek | Nízká | ✅ s Playwrightem |
| Remotion | npm + skilly | Zdarma do 3 lidí ve firmě ❓, jinak licence | Reels a animace z fotek | Střední, render na Intel Macu pomalejší | ✅ ve fázi videa |
| Generátory obrázků | API klíče, samostatně účtované | Orientačně (srpen 2026): Gemini Nano Banana ~0,039 $/obr., FLUX.2 pro ~0,03 $/obr., OpenAI gpt-image ~0,005–0,21 $/obr. | Pozadí, ilustrace. **Ne** pro zobrazení skutečných ubytování (autenticita) | Nízká | Odložit, nepovinné |
| n8n | Konektor v adresáři | Self-host zdarma, cloud placený ❓ | Složitější automatizace | Střední až vysoká | ❌ zatím ne. Většinu pokryjí plánované úlohy Clauda |
| Make | Konektor v adresáři | Free tarif ❓ (neověřeno) | Automatizace | Střední | ❌ zatím ne |
| Zapier | Konektor v adresáři | Placené | Automatizace | Nízká | ❌ zatím ne |
| Anthropic API | Samostatné účtování | Placené | Jen pro automatizace mimo Claude aplikace | — | ❌ teď ne, Pro stačí |

## Doporučený stack (minimální náklady)

**Hned, zdarma:** Google Sheets (kalendář a evidence), Canva (konektor), Metricool Free (plánování a analytika IG a FB s výstupem ke schválení), Google Drive (fotky).

**Grafika bez dalších nákladů:** HTML/CSS šablony → Playwright → PNG/JPG, Sharp na úpravu fotek, kontrola výstupů přes artifact-emulator. Šablony budou v repozitáři, takže jsou verzované a znovupoužitelné. Canva slouží k ruční editaci a inspiraci, ne k automatickému generování.

**Později:** oficiální GA4 MCP na Macu (zdarma, ale nastavení zabere asi 30 minut), Remotion pro Reels, Metricool Starter (20–25 $/měsíc), až 20 příspěvků měsíčně přestane stačit nebo bude potřeba delší historie analytiky.

**Ne teď:** Ahrefs, Windsor, Supermetrics, n8n, Make, Zapier, přímé Meta API, generátory obrázků, Anthropic API.

## Otevřené otázky pro onboarding

- Jaký nástroj na plánování příspěvků se dnes používá (Meta Business Suite, Metricool, jiný)?
- Má firma předplatné Ahrefs, Canva Pro, Semrush nebo jiné?
- Používá firma Slack?
- Kolik lidí ve firmě pracuje (kvůli licenci Remotion)?
