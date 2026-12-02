# 1. What is Web Scraping?
#   --Web scraping is the process of automatically collecting information from websites using a program.

import requests
from bs4 import BeautifulSoup

url = "https://example.com"

response = requests.get(url, timeout=10)

soup = BeautifulSoup(response.text, "html.parser")

print(soup.title.text)