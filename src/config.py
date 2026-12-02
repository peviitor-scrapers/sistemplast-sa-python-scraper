from pathlib import Path

COMPANY_CIF = "11438007"
COMPANY_NAME = "SISTEMPLAST SA"
REPOSITORY = "sistemplast-sa-python-scraper"
SCRAPER_FILE = REPOSITORY + "/scraper.py"
WEBSITE = "https://sistemplast.ro"
CAREER_PAGE = WEBSITE + "/cariere"
IDENTITY_SOURCE = "https://cuifirma.ro/firme/11438007-sistemplast-sa"
ANOFM_API = "https://mediere.anofm.ro/api/entity/vw_public_job_posting"
ANOFM_JOB = "https://mediere.anofm.ro/app/module/mediere/job/"
PEVIITOR_API = "https://api.peviitor.ro/v1"
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DEFAULT_MAX_AGE = 180

# Only these fields survive the source response. Descriptions and contacts are dropped.
SOURCE_FIELDS = (
    "id", "employer_tax_code", "employer_name", "occupation", "created_at",
    "job_expiry_date", "address_locality_name", "work_regime_id", "open_positions",
)

JOB_FIELDS = frozenset({
    "url", "title", "company", "cif", "date", "status", "location",
    "workmode", "expirationdate",
})
