import requests
from bs4 import BeautifulSoup

url = "https://techcrunch.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

headings = soup.find_all("h3")

articles = []

for heading in headings[:10]:
    title = heading.get_text(strip=True)
    articles.append(title)

print(articles)
for heading in headings[:10]:
    title = heading.get_text(strip=True)
    articles.append(title)

print(articles)
print("Number of titles found:", len(articles))

with open("headlines.txt", "w") as file:
    for article in articles:
        file.write(article + "\n")

print("Headlines saved to headlines.txt")
