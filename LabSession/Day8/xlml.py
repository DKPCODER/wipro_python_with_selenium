import requests
from lxml import html

url = "https://news.ycombinator.com"

response = requests.get(url, timeout=10)

tree = html.fromstring(response.content)

titles = tree.xpath("//span[@class='titleline']/a/text()")

for t in titles:
    print(t)
