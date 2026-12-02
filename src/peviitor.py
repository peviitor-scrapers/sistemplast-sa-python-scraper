import time
from urllib.parse import urlencode

from .config import CAREER_PAGE, COMPANY_CIF, COMPANY_NAME, JOB_FIELDS, PEVIITOR_API, SCRAPER_FILE, WEBSITE
from .http_client import HTTPFailure, ScraperError


def normalized_name(value):
    return " ".join(str(value).upper().replace(".", "").split())


def matches(actual, expected):
    return (actual.get("url") == expected["url"]
            and str(actual.get("cif", "")) == COMPANY_CIF
            and normalized_name(actual.get("company")) == normalized_name(COMPANY_NAME)
            and actual.get("title") == expected["title"])


class Peviitor:
    def __init__(self, client):
        self.client = client

    def company(self):
        result = self.client.json("GET", PEVIITOR_API + "/firme/company/?" + urlencode({"cif": COMPANY_CIF}))
        data = result.get("data")
        if result.get("success") is not True or not isinstance(data, list) or len(data) > 1:
            raise ScraperError("Unexpected peviitor company response.")
        if not data:
            return None
        company = data[0]
        if (str(company.get("id")) != COMPANY_CIF
                or normalized_name(company.get("company")) != normalized_name(COMPANY_NAME)):
            raise ScraperError("Company identity mismatch in peviitor; no data will be overwritten.")
        if company.get("status") not in (None, "", "activ"):
            raise ScraperError("The company is not active in peviitor.")
        if company.get("scraperFile") not in (None, "", SCRAPER_FILE, "sistemplast-sa-python-scraper"):
            raise ScraperError("Another scraper is registered for this company; investigate first.")
        return company

    def existing_jobs(self):
        all_jobs = {}
        for page in range(1, 1001):
            url = PEVIITOR_API + "/search/?" + urlencode({"company": COMPANY_NAME, "rows": 100, "page": page})
            try:
                result = self.client.json("GET", url)
            except HTTPFailure as error:
                if error.status == 404 and error.api_error == "No jobs found" and page == 1:
                    return {}
                raise
            response = result.get("response", {})
            docs, total = response.get("docs"), response.get("numFound")
            if not isinstance(docs, list) or not isinstance(total, int) or total < 0:
                raise ScraperError("Unexpected peviitor search response.")
            previous = len(all_jobs)
            for job in docs:
                if not isinstance(job, dict) or not job.get("url"):
                    raise ScraperError("Malformed job in peviitor search response.")
                all_jobs[job["url"]] = job
            if len(all_jobs) >= total:
                return all_jobs
            if len(all_jobs) == previous:
                raise ScraperError("Peviitor search pagination repeated or stopped early.")
        raise ScraperError("Peviitor search exceeded the pagination limit.")

    def save_company(self, current, today):
        # PUT is a replacement/upsert: preserve all existing documented fields.
        payload = dict(current or {})
        payload.update({"id": COMPANY_CIF, "company": COMPANY_NAME, "status": "activ",
                        "scraperFile": SCRAPER_FILE, "lastScraped": today.isoformat()})
        payload.setdefault("website", [WEBSITE])
        payload.setdefault("career", [CAREER_PAGE])
        result = self.client.json("PUT", PEVIITOR_API + "/firme/company/add/", payload)
        if result.get("success") is not True or str(result.get("id")) != COMPANY_CIF:
            raise ScraperError("Peviitor did not confirm the company upsert.")

    def upload_one(self, job):
        if set(job) - JOB_FIELDS:
            raise ScraperError("Unexpected job fields; upload refused to enforce data minimization.")
        result = self.client.json("POST", PEVIITOR_API + "/scraper/jobs/upload/", [job])
        if not result.get("success") or type(result.get("count")) is not int or result["count"] != 1:
            raise ScraperError("Peviitor did not confirm exactly one accepted job; pending state was preserved.")

    def verify_one(self, job, attempts=3):
        for attempt in range(attempts):
            actual = self.existing_jobs().get(job["url"], {})
            # Search can enrich location with a country. Every submitted city
            # must remain present, but extra source-independent labels are allowed.
            locations = actual.get("location")
            location_matches = ("location" not in job or
                                isinstance(locations, list) and
                                set(job["location"]).issubset(locations))
            if (matches(actual, job)
                    and location_matches
                    and ("workmode" not in job or actual.get("workmode") == job["workmode"])):
                return actual
            if attempt + 1 < attempts:
                time.sleep(2 ** attempt)
        raise ScraperError("Upload not confirmed: missing job or mismatched identity/location/workmode; pending state was preserved.")
