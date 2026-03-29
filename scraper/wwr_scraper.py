import requests
from bs4 import BeautifulSoup


def scrape_wwr(keyword):
    """Scrape jobs from weworkremotely.com"""
    url = f"https://weworkremotely.com/remote-jobs/search?utf8=%E2%9C%93&term={keyword}"
    jobs = []

    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        # WWR job listings are inside <li> under <section class="jobs">
        job_listings = soup.select("section.jobs ul li")

        for job in job_listings[:20]:
            try:
                # Skip header/divider elements
                if job.get("class") and "view-all" in " ".join(job.get("class", [])):
                    continue

                title_el = job.select_one("span.title")
                company_el = job.select_one("span.company")
                link_el = job.select_one("a")

                if not title_el:
                    continue

                href = link_el["href"] if link_el and link_el.get("href") else ""
                full_link = f"https://weworkremotely.com{href}" if href.startswith("/") else href

                jobs.append({
                    "title": title_el.get_text(strip=True),
                    "company": company_el.get_text(strip=True) if company_el else "N/A",
                    "link": full_link or url,
                    "source": "We Work Remotely",
                    "source_url": "https://weworkremotely.com",
                })
            except Exception:
                continue

    except Exception as e:
        print(f"[WWR] Error: {e}")

    return jobs
