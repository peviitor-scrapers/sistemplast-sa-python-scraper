# Istoric

## 0.3.0 — 2026-12-02

- Validare ANAF/CUIScan cu cache și fallback explicit înainte de scraping.
- Verificare aprofundată ANOFM și curățare explicită, limitată la auditul scraperului.
- Recuperarea separată a firmei, cu verificare implicită fără modificări.
- Monitorizarea schimbărilor subfolderului Python din șablonul de referință.
- Workflow-uri și teste pentru cele patru componente.

## 0.2.0 — 2026-12-02

- Badge-uri pentru teste, scraper, GitHub Pages și licență în README.
- Pagină de prezentare cu ofertele ANOFM și export numai din datele filtrate.
- Workflow pentru publicarea GitHub Pages la push și după rulările reușite ale scraperului.

## 0.1.0 — 2026-12-02

- Adaptare cerută: citirea JSON-ului complet în memorie, apoi selecția câmpurilor și construirea jobului fără datele excluse, după modelul colegei.

- Implementare pentru SISTEMPLAST SA, CUI 11438007, cu sursa ANOFM.
- Dry-run implicit, filtrare după CUI și valabilitate, paginare verificată.
- Minimizarea câmpurilor, teste de confidențialitate și validare funcțională.
- Publicare explicită, confirmarea indexării, audit și reluare după întrerupere.
- Workflow-uri pregătite pentru teste și rulare zilnică, fără publicare activată implicit.

- Corectarea verificării locației pentru răspunsuri peviitor îmbogățite cu țara; păstrarea avertizării despre expirare și la recuperarea publicării.
