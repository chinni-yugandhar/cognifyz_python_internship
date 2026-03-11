
# Intern Name: Chinni Yugandhar
# Task: Web Scraper - Scrape article titles and save to tx

import requests
from bs4 import BeautifulSoup

url = "https://example.com"
response = requests.get(url)
if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    
    titles = soup.find_all('h2')  # Change tag/class as needed
    
    file_name = "titles.txt"
    with open(file_name, "w", encoding="utf-8") as file:
        for i, title in enumerate(titles, start=1):
            text = title.get_text().strip()
            print(f"{i}. {text}")
            file.write(f"{i}. {text}\n")
else:
    print("Failed to retrieve the webpage.")