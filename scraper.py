from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

def scrape_indeed(job_title, location=""):
    options = Options()
    # options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    job_query = job_title.replace(" ", "+")
    loc_query = location.replace(" ", "+") if location else ""
    url = f"https://www.indeed.com/jobs?q={job_query}&l={loc_query}" if loc_query else f"https://www.indeed.com/jobs?q={job_query}"

    driver.get(url)
    time.sleep(5)

    try:
        jobs_elements = driver.find_elements(By.CSS_SELECTOR, "h2.jobTitle span")
    except:
        jobs_elements = []

    job_list = [f"[Indeed] {job.text}" for job in jobs_elements if job.text.strip() != ""]
    driver.quit()
    return job_list

def scrape_linkedin(job_title, location=""):
    options = Options()
    # options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    job_query = job_title.replace(" ", "%20")
    loc_query = location.replace(" ", "%20") if location else ""
    url = f"https://www.linkedin.com/jobs/search/?keywords={job_query}&location={loc_query}" if loc_query else f"https://www.linkedin.com/jobs/search/?keywords={job_query}"

    driver.get(url)
    time.sleep(5)

    wait = WebDriverWait(driver, 15)
    try:
        jobs_elements = wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "h3.base-search-card__title"))
        )
    except:
        jobs_elements = []

    job_list = []
    for job in jobs_elements:
        title = job.text.strip()
        if title and not any(c == "*" for c in title):
            job_list.append(f"[LinkedIn] {title}")

    driver.quit()
    return job_list

def scrape_jobs(job_title, location=""):
    indeed_jobs = scrape_indeed(job_title, location)
    linkedin_jobs = scrape_linkedin(job_title, location)
    return indeed_jobs + linkedin_jobs
