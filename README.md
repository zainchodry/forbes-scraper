# Forbes News Scraper (Python + Selenium + BeautifulSoup)

This project is a fully automated web scraper that extracts the latest news from **Forbes News** using **Selenium**, **BeautifulSoup**, and **Pandas**.

The scraper collects:

- News Title  
- Time Posted  
- Description  
- Created By  
- Role  

and stores everything in:

- `forbes_news.csv`
- `forbes_news.xlsx`

---

## 🚀 Features

- Uses **Selenium WebDriver** to load Forbes dynamic content.
- Scrapes fully rendered HTML with **BeautifulSoup**.
- Includes timeout protection using WebDriverWait.
- Saves clean structured data into CSV and Excel.
- Uses real browser user-agent to avoid getting blocked.
- Runs in **headless mode** (no browser window required).

---

## 🛠️ Technologies Used

- Python 3  
- Selenium  
- BeautifulSoup  
- Pandas  
- ChromeDriver  
- Chromium / Google Chrome  

---

## 📦 Installation

### 1. Clone the project

```bash
git clone https://github.com/zainchodry/forbes-scraper.git
cd forbes-scraper
