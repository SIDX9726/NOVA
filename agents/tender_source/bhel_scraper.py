import requests
from bs4 import BeautifulSoup

URL = "https://tenders.bhel.com/tenders"

def scrape_bhel_tenders(limit=5):
    url = "https://tenders.bhel.com/tenders"
    response = requests.get(url, timeout=15)

    soup = BeautifulSoup(response.text, "html.parser")

    tenders = []

    table = soup.find("table")
    if not table:
        return []

    rows = table.find_all("tr")[1:]  # skip header

    for row in rows[:limit]:
        cols = row.find_all("td")
        if len(cols) < 4:
            continue

        tender = {
            "nit": cols[0].get_text(strip=True),
            "description": cols[1].get_text(" ", strip=True),
            "unit": cols[2].get_text(strip=True),
            "opening_date": cols[3].get_text(strip=True),
        }

        tenders.append(tender)

    return tenders
