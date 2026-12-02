# Mentenanță SISTEMPLAST

## Validare ANAF

Validare automată înainte de scraping: ANAF → CUIScan → cache → configurație. Cache-ul este valabil 7 zile; la indisponibilitatea serviciilor poate fi folosit până la 30 de zile, marcat `stale`. Configurația singură are status `unknown`, nu presupus activ. Cache-ul păstrează doar CUI, denumire, status, sursă și data verificării.

Un CUI/nume diferit oprește rularea. Statusul inactiv oprește publicarea. Crearea sau recuperarea firmei cere status activ din sursă proaspătă ori cache de maximum 7 zile. Fallback-ul neconfirmat permite continuarea numai pentru o firmă deja activă în peviitor.

```console
python -m src.anaf --refresh
```

## Verificare și curățare

```console
python -m src.validate_jobs --dry-run
python -m src.validate_jobs --delete
```

Sunt verificate ofertele ANOFM, CUI-ul, expirarea, posturile disponibile și URL-ul. Curățarea vizează numai URL-uri ANOFM din auditul acestui scraper, cu identitate și `scraperFile` corecte. Dispariția din listă cere două verificări separate de cel puțin 24 de ore. Erorile de rețea sau datele ambigue nu autorizează ștergerea. Rezultatul ștergerii este confirmat în căutare; auditul istoric este păstrat.

Workflow **Deep Validate Jobs**: zilnic fără ștergere; manual se poate activa `delete`. Raport: `data/deep-validation.json`. Fără audit disponibil pe runner, joburile sunt omise de la curățare. Cache-ul GitHub poate expira; păstrează `data/` local.

## Recuperarea firmei

```console
python -m src.recover_company --dry-run
python -m src.recover_company --apply
```

Reface firma lipsă sau câmpurile necesare necompletate, păstrează metadatele existente și confirmă rezultatul. Nu publică/șterge joburi. Workflow **Recovery from DISASTER**: exclusiv manual, `apply` dezactivat implicit. Raport: `data/recovery-report.json`.

## Verificarea șablonului

```console
python -m scripts.check_template
```

Monitorizează subfolderul `scraper-py` din `peviitor-scrapers/Brewtality-3-16`, referința folosită și de Betfair. Baseline-ul analizat este în `config/template.json`. Workflow **Template Sync Check**: săptămânal și manual; semnalează schimbările și oferă link de comparație. Nu modifică automat codul/baseline-ul și nu deschide issues. Raport: `data/template-sync.json`.
