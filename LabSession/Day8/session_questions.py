from bs4 import BeautifulSoup
import requests


# =====================================================
# SECTION 1 : BASIC HTML PARSING
# =====================================================

print("\nQ1. Install and import BeautifulSoup and parse a small HTML string")

html = """
<html>
  <head><title>Test Page</title></head>
  <body>
    <h1>Welcome</h1>
    <p>This is a paragraph.</p>
    <a href="https://example.com">Link</a>
  </body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")


print("\nQ2. Extract the title text")
print("Answer:", soup.title.text)


print("\nQ3. Extract the <h1> text")
print("Answer:", soup.h1.text)


print("\nQ4. Extract the paragraph text")
print("Answer:", soup.p.text)


print("\nQ5. Find the first <a> tag and print its href attribute")
a = soup.find("a")
print("Answer:", a["href"])


print("\nQ6. Use .prettify() to format parsed HTML")
print("Answer:\n", soup.prettify())


print("\nQ7. What is the difference between find() and find_all() ?")
print("find() ->", soup.find("p"))
print("find_all() ->", soup.find_all("p"))



# =====================================================
# SECTION 2 : PRODUCT SCRAPING SAMPLE
# =====================================================

print("\nQ8. Scrape product details from e-commerce sample page")

html2 = """
<html>
<body>
<div class="product">
  <h2 class="name">Phone X</h2>
  <span class="price">$500</span>
  <span class="rating">4.5</span>
  <span class="availability">In Stock</span>
</div>
</body>
</html>
"""

soup2 = BeautifulSoup(html2, "html.parser")

name = soup2.find(class_="name").text
price = soup2.find(class_="price").text
rating = soup2.find(class_="rating").text
availability = soup2.find(class_="availability").text

print("Product Name:", name)
print("Price:", price)
print("Rating:", rating)
print("Availability:", availability)



# =====================================================
# SECTION 3 : EXTRACT IMAGE URLS FROM WEBSITE
# =====================================================

print("\nQ9. Extract all image URLs from a webpage")

try:
    url = "https://example.com"
    r = requests.get(url, timeout=10)

    soup3 = BeautifulSoup(r.text, "html.parser")

    imgs = soup3.find_all("img")

    print("Image URLs Found:")
    for i in imgs:
        src = i.get("src")
        if src:
            print(src)

except Exception as e:
    print("Error:", e)
