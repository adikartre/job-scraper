from .bsj_scraper import scrape_bsj
from .wwr_scraper import scrape_wwr
from .web3_scraper import scrape_web3


def scrape_all(keyword):
    """Run all scrapers and combine results."""
    results = {
        "keyword": keyword,
        "bsj": scrape_bsj(keyword),
        "wwr": scrape_wwr(keyword),
        "web3": scrape_web3(keyword),
    }
    return results
