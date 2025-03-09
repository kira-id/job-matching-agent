import re
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Set up the WebDriver
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
# chrome_options.add_argument("--disable-extensions")
# chrome_options.add_argument("--disable-gpu")
# chrome_options.add_argument("--no-sandbox") # linux only
chrome_options.add_argument("--headless=new") # for Chrome >= 109
# chrome_options.add_argument("--headless")
chrome_options.headless = True # also works
driver = webdriver.Chrome(options=chrome_options)
# driver = webdriver.Chrome()  # or webdriver.Firefox()

def parse_job_type(text):
    text = text.lower()
    if "full time" in text:
        return "full_time"
    elif "kontrak" in text:
        return "contract"

    return "not_full_time"


try:
    # Open the website
    driver.get("https://id.jobstreet.com/")
    
    wait = WebDriverWait(driver, 10)  # Set timeout to 10 seconds

    # Wait for the search input field to be present
    search_input = wait.until(EC.presence_of_element_located((By.ID, "keywords-input")))
    search_input.send_keys("Software Engineer")

    # Find location input and enter Jakarta
    location_input = wait.until(EC.presence_of_element_located((By.ID, "SearchBar__Where")))
    location_input.send_keys("Jakarta")

    # Click the search button
    search_button = wait.until(EC.element_to_be_clickable((By.ID, "searchButton")))
    search_button.click()

    # Wait for search results to load
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "gepq850.eihuid5b.eihuidhf.eihuid6n")))

    time.sleep(1)

    # Find all parent divs with the specified class
    parent_divs = driver.find_elements(
        By.CSS_SELECTOR,
        'article.gepq850.gepq851.eihuid8n.eihuid8o.eihuid7j.eihuid7k.eihuidav.eihuidaw.eihuid9r.eihuid9s.eihuidh.eihuid67.eihuid5f.k5millb.k5mill9.k5milla.i7p5ej18.i7p5ej1b.eihuid33.eihuid36')

    # act and print text from each div
    for div in parent_divs:
        row = div.find_element(By.CSS_SELECTOR, "div.gepq850.eihuid5b.eihuidhf.eihuid6v").text    
        split_lines = row.splitlines()    
        there_is_price = bool(re.search(r"Rp .* – Rp .* per month", split_lines[5]))
        extracted_lines = {
            "job-title": split_lines[0],
            "company": split_lines[2],
            "full_time": parse_job_type(split_lines[3]),
            "location": split_lines[4],
            "classification": split_lines[7 + int(there_is_price)].split(": ")[-1],
            "job": split_lines[6 + int(there_is_price)],
            "salary_range": split_lines[5] if there_is_price else "",
            "link": div.find_element(By.CSS_SELECTOR, "a.gepq850.gepq85f.gepq850.gepq85f.eihuid5j.eihuidj.eihuidk.eihuidl.eihuidm.eihuid7").get_attribute("href")
        }
        
        # Open job detail in a new tab
        original_window = driver.current_window_handle
        driver.execute_script("window.open(arguments[0]);", extracted_lines["link"])
        driver.switch_to.window(driver.window_handles[-1])
        
        try:
            # Wait for the job description element to be present
            # (Replace 'div.job-description-selector' with the actual selector for the job description)
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-automation=\"jobAdDetails\"]"))
            ).text
            
            job_description = "\n".join([element.text for element in driver.find_elements(By.CSS_SELECTOR, "div.gepq850.eihuid5b.eihuidhf.eihuid77 > section")])

            # Wait for the apply button and get its link
            # (Replace 'a.apply-button-selector' with the actual selector for the apply link)
            apply_link = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "a[data-automation=\"job-detail-apply\"]"))
            ).get_attribute("href")
        except Exception as e:
            job_description = ""
            apply_link = ""
        
        # Add the new data to your dictionary
        extracted_lines["job_description"] = job_description
        extracted_lines["apply_link"] = apply_link

        # Close the detail tab and switch back to the original search results
        driver.close()
        driver.switch_to.window(original_window)
        
        print(extracted_lines)
        print("=" * 50)


finally:
    driver.quit()  # Close the browser
