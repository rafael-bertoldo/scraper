import requests
from bs4 import BeautifulSoup


def fetch_jobs():
    url = "https://br.indeed.com/jobs?q=c%23+.net&l=Remoto"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept": "text/html,application/xhtml+xml",
        "Connection": "keep-alive",
    }

    response = requests.get(url, headers=headers)
    print(f"Fetching jobs from: {url} - Status Code: {response.status_code}")

    if response.status_code != 200:
        print(f"Failed to fetch jobs: {response.status_code}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    jobs = []

    for job_card in soup.select(".job_been_beacon")[:10]:
        title_tag = job_card.select_one("h2")
        company_tag = job_card.select_one(".companyName")
        location_tag = job_card.select_one(".companyLocation")
        link_tag = job_card.select_one("a")

        if title_tag and company_tag and location_tag and link_tag:
            job = {
                "title": title_tag.get_text(strip=True),
                "company": company_tag.get_text(strip=True),
                "location": location_tag.get_text(strip=True),
                "url": "https://www.indeed.com" + link_tag["href"],
            }
            jobs.append(job)

    return jobs
