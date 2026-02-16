from bs4 import BeautifulSoup

html = "<html><body><h1>Hello</h1></body></html>"

soup = BeautifulSoup(html, "html.parser")

print(soup.prettify())

# Find First Tag (find)
from bs4 import BeautifulSoup

html = """
<html>
<body>
<p>First</p>
<p>Second</p>
</body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")

tag = soup.find("p")
print(tag.text)

# Find All Tags (find_all)
from bs4 import BeautifulSoup

from bs4 import BeautifulSoup

html = """
<html>
<body>
<p>First</p>
<p>Second</p>

<a href="http://books.toscrape.com/">Books Site</a>
<a href="https://google.com">Google</a>

</body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")

links = soup.find_all("a")

for link in links:
    print(link.get("href"))

soup = BeautifulSoup(html, "html.parser")

tags = soup.find_all("p")

for t in tags:
    print(t.text)

# using url

# import requests
# from bs4 import BeautifulSoup
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}
# url = "http://books.toscrape.com/"
#
# res = requests.get(url, timeout=10)
#
# soup = BeautifulSoup(res.text, "html.parser")
#
# books = soup.find_all("article", class_="product_pod")
#
# for b in books:
#     title = b.h3.a["title"]
#     price = b.find("p", class_="price_color").text
#     availability = b.find("p", class_="instock availability").text.strip()
#
#     print(title, price, availability)


# extracting book details

import requests
from bs4 import BeautifulSoup
import time   # used to add delay between requests (good practice)

# Headers make request look like real browser request
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

# Base URL for pagination (page-1, page-2, page-3 ...)
base = "http://books.toscrape.com/catalogue/page-{}.html"

# Used to create full product link
home = "http://books.toscrape.com/catalogue/"

page = 1                 # start from page 1
max_pages = 50           # total pages in site (safety limit)

all_books = []           # store all book data

# Loop through pages
while page <= max_pages:

    # Create page URL dynamically
    url = base.format(page)

    try:
        # Send GET request with headers + timeout
        res = requests.get(url, headers=headers, timeout=10)

        # If page not found or blocked → stop loop
        if res.status_code != 200:
            print("Stopped at page:", page)
            break

        # Parse HTML using BeautifulSoup
        soup = BeautifulSoup(res.text, "html.parser")

        # Find all book containers
        books = soup.find_all("article", class_="product_pod")

        # If no books found → stop loop
        if not books:
            break

        print("Scraping Page:", page)

        # Loop through each book
        for b in books:

            # Extract book title
            title = b.h3.a["title"]

            # Extract price
            price = b.find("p", class_="price_color").text

            # Extract stock availability
            stock = b.find("p", class_="instock availability").text.strip()

            # Extract rating (stored in class like star-rating Three)
            rating = b.find("p", class_="star-rating")["class"][1]

            # Create full product link
            link = home + b.h3.a["href"]

            # Store data in list
            all_books.append([title, price, stock, rating, link])

        # Delay to avoid too fast requests (important for real sites)
        time.sleep(1)
        if page==11:
            break
        # Move to next page
        page += 1

    except requests.exceptions.RequestException as e:
        print("Request Error:", e)
        break


print("\nTotal Books Extracted:", len(all_books))

# Print first 10 books (preview)
for b in all_books[:10]:
    print(b)
