"""import csv
from scraper import fetch_soup, extract_jobs

URL = "https://wuzzuf.net/a/Entry-Level-Jobs-in-Egypt?filters%5Bcareer_level%5D%5B0%5D=Entry%20Level&start=1"

def main():
    soup = fetch_soup(URL)
    jobs = extract_jobs(soup)

    with open("data/jobs.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["title", "company", "location"]
    )
    
    writer.writeheader()
    writer.writerows(jobs)


    for job in jobs :
        print(job)
if __name__ == "__main__":
    main()"""

import csv
from scraper import fetch_soup, extract_jobs

URL = "https://wuzzuf.net/a/Entry-Level-Jobs-in-Egypt?filters%5Bcareer_level%5D%5B0%5D=Entry%20Level&start=2"
#https://wuzzuf.net/a/Entry-Level-Jobs-in-Egypt?filters%5Bcareer_level%5D%5B0%5D=Entry%20Level&start=1
def main():
    # 1. Fetch and parse the page
    soup = fetch_soup(URL)

    # 2. Extract structured job data
    jobs = extract_jobs(soup)

    # 3. Save data to CSV
    with open("data/jobs.csv", mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["title", "company", "location"]
        )
        writer.writeheader()
        writer.writerows(jobs)

    print("✅ jobs.csv created successfully!")

if __name__ == "__main__":
    main()
