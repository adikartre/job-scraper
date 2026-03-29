import requests
from bs4 import BeautifulSoup


def scrape_bsj(keyword):
    """Scrape jobs from berlinstartupjobs.com"""
    url = f"https://berlinstartupjobs.com/skill-areas/{keyword}/"
    jobs = []

    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        job_listings = soup.select("li.bsj-jlid")

        for job in job_listings[:20]:
            try:
                title_el = job.select_one("h4 a")
                company_el = job.select_one("a.bsj-jlid__company-link")
                link_el = job.select_one("h4 a")

                if title_el:
                    jobs.append({
                        "title": title_el.get_text(strip=True),
                        "company": company_el.get_text(strip=True) if company_el else "N/A",
                        "link": link_el["href"] if link_el and link_el.get("href") else url,
                        "source": "Berlin Startup Jobs",
                        "source_url": "https://berlinstartupjobs.com",
                    })
            except Exception:
                continue

    except Exception as e:
        print(f"[BSJ] Error: {e}")

    return jobs
