import requests
from bs4 import BeautifulSoup
import math
import pandas as pd
import time

# Selenium imports
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# Lists to store job IDs and final job info
job_ids = []
jobs_info = []

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/107.0.0.0 Safari/537.36"
}

target_job = "Software Engineer"
target_location = "Jakarta"

# Build the search URL for LinkedIn job postings
search_url = f"https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords={target_job}&location={target_location}&start={{}}"

# Loop over pages (117 jobs assumed, 25 per page)
for i in range(0, math.ceil(117 / 25)):
    res = requests.get(search_url.format(i), headers=headers)
    soup = BeautifulSoup(res.text, 'html.parser')
    alljobs_on_page = soup.find_all("li")
    print("Jobs on page:", len(alljobs_on_page))
    for job_li in alljobs_on_page:
        try:
            # Extract the job id from the base-card div's data-entity-urn attribute
            jobid = job_li.find("div", {"class": "base-card"}).get('data-entity-urn').split(":")[3]
            job_ids.append(jobid)
        except Exception as e:
            continue

# URL template to get job posting details
job_url_template = 'https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{}'

# Set up Selenium WebDriver (using headless Chrome)
options = Options()
options.headless = True
driver = webdriver.Chrome(options=options)
driver.implicitly_wait(5)  # seconds

# Loop over each job id to get additional details
for job_id in job_ids:
    o = {}
    job_url = job_url_template.format(job_id)
    
    # --- Using requests/BeautifulSoup for static info ---
    resp = requests.get(job_url, headers=headers)
    soup = BeautifulSoup(resp.text, 'html.parser')
    try:
        o["company"] = soup.find("div", {"class": "top-card-layout__card"}).find("a").find("img").get('alt')
    except Exception as e:
        o["company"] = None

    try:
        o["job-title"] = soup.find("div", {"class": "top-card-layout__entity-info"}).find("a").text.strip()
    except Exception as e:
        o["job-title"] = None

    try:
        o["level"] = soup.find("ul", {"class": "description__job-criteria-list"}).find("li")\
                        .text.replace("Seniority level", "").strip()
    except Exception as e:
        o["level"] = None

    # --- Using Selenium for dynamic content: job description and apply link ---
    driver.get(job_url)
    time.sleep(2)  # give the page a moment to load

    # Try to locate the apply button and extract its href
    try:
        # The XPath below is an example. You might need to adjust the class name or selector based on actual page structure.
        apply_button = driver.find_element(By.XPATH, '//a[contains(@class, "apply-button")]')
        o["apply_link"] = apply_button.get_attribute("href")
    except Exception as e:
        o["apply_link"] = None

    # Try to extract the job description text.
    try:
        # First try a common class for LinkedIn job descriptions.
        description_element = driver.find_element(By.CSS_SELECTOR, "div.show-more-less-html__markup")
        o["job_description"] = description_element.text
    except Exception as e:
        try:
            # Fallback option if the first selector fails.
            description_element = driver.find_element(By.CSS_SELECTOR, "div.description__text")
            o["job_description"] = description_element.text
        except Exception as e:
            o["job_description"] = None

    print(o)
    jobs_info.append(o)

# Quit the Selenium driver
driver.quit()

# Save the results to a CSV file using pandas
df = pd.DataFrame(jobs_info)
df.to_csv('linkedinjobs.csv', index=False, encoding='utf-8')
print(jobs_info)
