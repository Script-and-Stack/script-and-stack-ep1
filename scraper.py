import requests
from bs4 import BeautifulSoup

# Paste your deployed Google Apps Script Web App URL here
WEBHOOK_URL = "https://script.google.com/macros/s/AKfycbzeKcTxPyOvt0dkekW7YnttZIKJ7Mi4HRsTNX3pWpuaioUQSdZqk5g8A3r31XvZET6b/exec"

def fetch_sample_data():
    """
    Demo scraper: grabs sample book data from Books to Scrape (safe for demos).
    """
    target_url = "http://books.toscrape.com/"
    response = requests.get(target_url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Grab the first product on the page
    first_book = soup.select_one("article.product_pod")
    title = first_book.select_one("h3 a")["title"]
    price = first_book.select_one(".price_color").text
    relative_link = first_book.select_one("h3 a")["href"]
    full_link = f"http://books.toscrape.com/{relative_link}"
    
    return {
        "title": title,
        "price": price,
        "url": full_link
    }

def push_to_sheets(payload):
    print(f"Sending payload: {payload}")
    # Google Apps Script web apps return a 302 redirect on POST, so requests handles it seamlessly
    response = requests.post(WEBHOOK_URL, json=payload)
    
    if response.status_code == 200:
        print(" Successfully logged to Google Sheets!")
    else:
        print(f" Failed to log. Status code: {response.status_code}, Response: {response.text}")

if __name__ == "__main__":
    data = fetch_sample_data()
    push_to_sheets(data)