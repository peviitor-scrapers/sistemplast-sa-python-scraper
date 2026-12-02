# Verificare — SISTEMPLAST SA, CUI 11438007

Verificat la 2 decembrie 2026, conform capitolului 13 din scraper-doc.

## Rezultate

- Identitatea juridică a firmei a fost verificată în cuifirma.ro.
- Înainte de publicare, firma și joburile sale lipseau din API-ul peviitor; nu a fost găsit un scraper public pentru această firmă în sursele consultate.
- Sursa este ANOFM, conform indicațiilor din meeting relatate de inițiatoare.
- Cele 26 de teste offline au trecut; raport: `test-results/offline-tests.txt`.
- Dry-run-ul real a găsit o ofertă validă pentru CUI 11438007.
- Prima publicare a fost acceptată de API; firma a fost creată și jobul a fost găsit în căutarea reală.
- URL, titlu, companie, CUI, localitate și workmode au fost verificate în API.
- Verificarea locației a fost corectată să accepte țara adăugată de API, păstrând verificarea localității trimise.
- Inițiatoarea a confirmat apariția jobului în interfața peviitor și deschiderea anunțului ANOFM la click.
- Reluarea comenzii a încheiat cu `upload_complete`: zero uploaduri noi, o ofertă deja existentă, zero publicări pending.
- Auditul local conține exact o dată URL-ul ofertei, iar `uploaded_urls_total` este 1.

## Oferta verificată

[TINICHIGIU ÎN CONSTRUCTII — ANOFM #3461214](https://mediere.anofm.ro/app/module/mediere/job/3461214), SISTEMPLAST SA, CUI 11438007, Râmnicu Vâlcea, on-site.

## Minimizarea datelor

Descrierile, contactele, CV-urile și datele candidaților/aplicațiilor sunt excluse din joburile salvate, loguri și upload. JSON-ul ANOFM complet este primit în memorie, apoi sunt selectate câmpurile necesare. Nu este salvat răspunsul brut; nu se afirmă absența datelor excluse din memoria temporară.

## Limitare observată

`expirationdate` este null în căutarea peviitor, deși payloadul include data de expirare. Scraperul filtrează local ofertele expirate și semnalează diferența în stare. Această limitare a backendului rămâne deschisă.

## Următorii pași

Trimiterea corecției și a raportului în repository-ul GitHub existent, apoi activarea uploadului programat și verificarea primei rulări GitHub Actions.

## Prezentare repository

Au fost pregătite badge-urile README, pagina docs/index.html și workflow-ul GitHub Pages. Cele 28 de teste offline au trecut, inclusiv filtrarea datelor publicate în pagină. Activarea Pages, prima publicare și setarea About/topics pe GitHub rămân de efectuat de inițiatoare.

## Cele patru componente de mentenanță

Validarea ANAF/CUIScan cu cache, verificarea aprofundată/curățarea, monitorizarea șablonului și recuperarea firmei au fost implementate local. Au trecut 50 de teste offline. Verificarea reală a firmei a folosit fallback-ul CUIScan; dry-run-ul scraperului și al verificării aprofundate au găsit aceeași ofertă activă, fără candidat de ștergere. Recuperarea în dry-run a confirmat că firma există și este completă. Șablonul monitorizat corespunde baseline-ului. Nu s-au efectuat uploaduri, ștergeri sau modificări ale firmei în producție. Workflow-urile noi trebuie trimise și verificate pe GitHub.
