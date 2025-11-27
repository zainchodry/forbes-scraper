import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pandas as pd
import random

options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

driver = webdriver.Chrome(options=options)
driver.set_page_load_timeout(120)  # Set page load timeout

data = {
    "Title": [],
    "Time Posted": [],
    "Description": [],
    "Created By": [],
    "Role": []
}

try:
    url = "https://www.forbes.com/news/"

    print(f"Navigating to {url}")
    driver.get(url)

    # Use WebDriverWait instead of time.sleep
    WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.WjVFB823")))

    soup = BeautifulSoup(driver.page_source, 'html.parser')

    news = soup.select("div.WjVFB823")

    for new in news:
        titles = new.select("h3.HNChVRGc")
        times = new.select("time.ycHdAQ4U.jMF46RP6")
        descriptions = new.select("span.Ccg9Ib-7")
        createds_by = new.select("a._4tin10wS.YbfXuVMn")
        roles = new.select("p.AtUb4gy8")

        for i in range(min(len(titles), len(times), len(descriptions), len(createds_by), len(roles))):
            title = titles[i].get_text(strip=True) if i < len(titles) else "N/A"
            time_posted = times[i].get_text(strip=True) if i < len(times) else "N/A"
            description = descriptions[i].get_text(strip=True) if i < len(descriptions) else "N/A"
            created_by = createds_by[i].get_text(strip=True) if i < len(createds_by) else "N/A"
            role = roles[i].get_text(strip=True) if i < len(roles) else "N/A"

            data["Title"].append(title)
            data["Time Posted"].append(time_posted)
            data["Description"].append(description)
            data["Created By"].append(created_by)
            data["Role"].append(role)

            print(f"Scraped: {title}")
            print(f"Time Posted: {time_posted}")
            print(f"Description: {description}")
            print(f"Created By: {created_by}")
            print(f"Role: {role}")
            print("-" * 40)

    df = pd.DataFrame(data)
    df.to_csv("forbes_news.csv", index=False)
    df.to_excel("forbes_news.xlsx", index=False)
    print("Data saved to forbes_news.csv and forbes_news.xlsx")

except Exception as e:
    print(f"An error occurred: {e}")
finally:
    driver.quit()
