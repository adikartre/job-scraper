import requests
from bs4 import BeautifulSoup


def scrape_web3(keyword):
    """Scrape jobs from web3.career"""
    url = f"https://web3.career/{keyword}-jobs"
    jobs = []

    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        # web3.career uses table rows for job listings
        job_rows = soup.select("table.table tbody tr")

        for row in job_rows[:20]:
            try:
                title_el = row.select_one("h2 a") or row.select_one("td a")
                company_el = row.select_one("td h3") or row.select_one(".company")

                if not title_el:
                    continue

                href = title_el.get("href", "")
                full_link = f"https://web3.career{href}" if href.startswith("/") else href

                jobs.append({
                    "title": title_el.get_text(strip=True),
                    "company": company_el.get_text(strip=True) if company_el else "N/A",
                    "link": full_link or url,
                    "source": "Web3 Career",
                    "source_url": "https://web3.career",
                })
            except Exception:
                continue

    except Exception as e:
        print(f"[Web3] Error: {e}")

    return jobs
