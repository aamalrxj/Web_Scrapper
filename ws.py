import requests
from bs4 import BeautifulSoup

# Target website (sample demo store)
url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"

# Get the HTML content
response = requests.get(url)
if response.status_code != 200:
    print("Failed to load page.")
    exit()

# Parse with BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

# Find product containers
products = soup.find_all("div", class_="thumbnail")
results = []

for prod in products:
    name_tag = prod.find("a", class_="title")
    price_tag = prod.find("h4", class_="price")
    if name_tag and price_tag:
        name = name_tag.text.strip()
        price = price_tag.text.strip()
        results.append((name, price))
        print(f"{name}: {price}")

# Optionally: save to CSV
import csv
with open("products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Product", "Price"])
    writer.writerows(results)

print("\nSaved:", len(results), "products to products.csv")
