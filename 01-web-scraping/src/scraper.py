# Scraper responsibilities:
# 1. Fetch the page
# 2. Parse HTML
# 3. Extract job cards
# 4. Extract fields safely
# 5. Return structured data

import requests 
from bs4 import BeautifulSoup
# soup means the parsed HTML document
def fetch_soup(url):
    response = requests.get(url)
    response.raise_for_status() # Ensure we got a successful response
    return BeautifulSoup(response.text,"lxml")

def extract_jobs(soup):
    """
    Extracts job title, company name, and location from a parsed HTML document.
    Returns a list of dictionaries.

    """
    jobs= []

    job_cards= soup.find_all("div", class_ ="css-ghe2tq")

    for job in job_cards:
        title_tag = job.find("h2")    

        if title_tag:
            title = title_tag.get_text(strip=True)

        else:
            title = None

        company_tag = job.find("a",class_="css-ipsyv7")
        if company_tag:
            company = company_tag.get_text(strip=True)
        else:
            company = None

        location_tag = job.find(
            "span",
            class_=lambda x:x and x.startswith ("css-16x")
        )
        
        if location_tag:
            location = location_tag.get_text("",strip=True)
        else:
            location = None


        jobs.append({
            "title":title,
            "company":company,
            "location":location
        })

        

    return jobs
