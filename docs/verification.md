# Verificare inițială — 2 decembrie 2026

## Rezultate reale, fără publicare

- Identitate: **SISTEMPLAST SA, CUI 11438007**, verificată în [cuifirma.ro](https://cuifirma.ro/firme/11438007-sistemplast-sa).
- Au fost verificate repository-urile publice ale organizației peviitor-scrapers și repository-uri istorice ale peviitor-ro; nu a fost găsită o implementare pentru SISTEMPLAST/11438007. Această constatare privește sursele publice consultate, nu repository-uri private.
- API-ul de firme peviitor a returnat zero înregistrări pentru CUI 11438007. Căutarea după companie a returnat `No jobs found`.
- `python -X utf8 scraper.py --dry-run` a terminat cu exit code 0.
- Începutul rulării: `2026-12-02T12:20:45.910685+00:00` (14:20:45 în România).
- ANOFM: o ofertă citită, o ofertă validă, zero respingeri.
- Job candidat: [TINICHIGIU ÎN CONSTRUCTII, oferta 3461214](https://mediere.anofm.ro/app/module/mediere/job/3461214), Râmnicu Vâlcea, on-site.
- URL-ul public al ofertei a răspuns HTTP 200 fără redirecționare către altă pagină.
- **Zero joburi publicate; firma nu a fost creată în peviitor.**

## Teste locale

Raportul reproductibil este în `docs/test-results/offline-tests.txt`. Testele nu trimit cereri către servicii reale.

Acoperă minimizarea datelor (inclusiv sentinele fictive în descrieri/contacte/CV-uri), datele invalide/expirate, CUI greșit, paginare incompletă sau repetată, răspunsuri API ambigue, păstrarea metadatelor firmei, confirmarea indexării, deduplicarea și recuperarea după o publicare întreruptă. Simulările uploadului nu demonstrează că un upload real a fost efectuat.

## Ce rămâne

- Crearea repository-ului în organizația `peviitor-scrapers`, commit și push.
- Rularea explicită `--upload` pentru crearea firmei și publicare, urmată de verificarea în căutarea reală peviitor.
- Activarea și observarea workflow-urilor pe GitHub; momentan există doar fișierele de configurare.

Sursa ANOFM diferă de recomandarea paginii proprii a angajatorului din capitolul 09; această alegere a fost cerută explicit pentru proiect. Nu declarăm toate capitolele documentației încheiate.

## Capitolul 16

În fișierele generate și în datele pregătite pentru upload nu există descrieri, persoane de contact, e-mailuri, telefoane, adrese stradale, CV-uri, date de candidați sau aplicații. Nu sunt salvate răspunsurile HTTP brute. După adaptarea la modelul colegei, JSON-ul complet este citit în memorie, apoi `fetch_offers` selectează numai câmpurile necesare și `convert_offer` construiește jobul separat. Testele offline au fost rulate din nou după modificare. Proba reală de dry-run de mai sus a fost efectuată înaintea acestei adaptări. Nu se afirmă absența datelor excluse din memoria temporară.

## Limitare API peviitor

Implementarea publică a uploadului nu transmitea `expirationdate` către Solr. Expirarea este folosită local pentru filtrare; persistența în peviitor trebuie verificată după un upload real. Vezi explicația din README.
