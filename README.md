# SISTEMPLAST SA — scraper Python

[![Automation Tests](https://github.com/peviitor-scrapers/sistemplast-sa-python-scraper/actions/workflows/tests.yml/badge.svg)](https://github.com/peviitor-scrapers/sistemplast-sa-python-scraper/actions/workflows/tests.yml)
[![Oportunitati si Cariere](https://github.com/peviitor-scrapers/sistemplast-sa-python-scraper/actions/workflows/scraper.yml/badge.svg)](https://github.com/peviitor-scrapers/sistemplast-sa-python-scraper/actions/workflows/scraper.yml)
[![Version](https://img.shields.io/badge/version-0.3.0-blue)](CHANGELOG.md)
[![Test Results](https://img.shields.io/badge/test--results-HTML-9b59b6)](https://peviitor-scrapers.github.io/sistemplast-sa-python-scraper/test-results/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Website](https://img.shields.io/website?url=https%3A%2F%2Fpeviitor.ro&label=peviitor.ro)](https://peviitor.ro/)
[![API](https://img.shields.io/website?url=https%3A%2F%2Fapi.peviitor.ro%2F&label=api.peviitor.ro)](https://api.peviitor.ro/)
[![GitHub Pages](https://img.shields.io/github/deployments/peviitor-scrapers/sistemplast-sa-python-scraper/github-pages?label=GitHub%20Pages)](https://peviitor-scrapers.github.io/sistemplast-sa-python-scraper/)

Scraper pentru joburile **SISTEMPLAST SA** (CUI **11438007**) din ANOFM, pentru [peviitor.ro](https://peviitor.ro/).

[Prezentare și oferte — GitHub Pages](https://peviitor-scrapers.github.io/sistemplast-sa-python-scraper/)

## Sursă

Firma are [site propriu](https://sistemplast.ro/) și o pagină generală de cariere. Sursa ofertelor pentru acest scraper este API-ul public ANOFM, filtrat după CUI:

```text
https://mediere.anofm.ro/api/entity/vw_public_job_posting?rowCount=100&employer_tax_code=11438007
```

Fiecare job primește URL-ul oficial `https://mediere.anofm.ro/app/module/mediere/job/<id>`, verificat prin HTTP.

## Verificare anti-dublare

Rezultate la 2 decembrie 2026, înainte de publicare:

| Verificare | Rezultat |
| --- | --- |
| `GET /v1/firme/company/?cif=11438007` | Firma nu exista în core |
| `GET /v1/search/?company=SISTEMPLAST%20SA&page=1&rows=100` | 404 — niciun job găsit |

## Reguli aplicate

- Filtrare exactă după CUI; oferte de maximum 180 de zile, neexpirate.
- Răspunsul JSON este citit în memorie, apoi sunt selectate numai câmpurile necesare.
- Descrierile, contactele, CV-urile și datele candidaților/aplicanților nu sunt incluse în joburi, fișiere sau loguri.
- Paginarea ANOFM folosește un POST de căutare, fără modificarea datelor sursei.
- Dry-run implicit; publicarea se face cu `--upload`.
- Starea și URL-urile publicate sunt păstrate în `data/` pentru reluare și evitarea duplicatelor.

## Rulare

Python 3.11+, fără dependențe externe:

```console
python -m unittest discover -s tests -v
python scraper.py               # dry-run
python scraper.py --upload      # publicare și verificarea indexării
```

Workflow-ul din `.github/workflows/` este configurat zilnic, cu teste și dry-run. Pentru upload programat, setează variabila repository-ului `PEVIITOR_UPLOAD_ENABLED=true`.

Pagina de prezentare se publică prin workflow-ul **GitHub Pages** și se actualizează după rulările reușite ale scraperului. Configurare inițială: **Settings → Pages → Source: GitHub Actions**. Topics: `job-seeker-ro-spider`, `peviitor-ro`.

## Detalii

- Localitatea `RAMNICU VALCEA` este normalizată la `Râmnicu Vâlcea`.
- Regimul de muncă este mapat la `on-site`, `hybrid` sau `remote` când este cunoscut.
- O ofertă ANOFM produce un singur job, indiferent de numărul posturilor disponibile.
- [Raportul verificărilor și limitările cunoscute](docs/verification.md).
- [Validare ANAF, curățare, recuperare și verificarea șablonului](docs/maintenance.md).
