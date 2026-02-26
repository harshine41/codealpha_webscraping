import requests
from bs4 import BeautifulSoup
import pandas as pd

# Target URL (public demo site)
URL = "https://quotes.toscrape.com/"

# Send HTTP request
response = requests.get(URL)

# Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Lists to store extracted data
quotes = []
authors = []
tags = []

# Extract data
for quote_block in soup.find_all("div", class_="quote"):
    quote = quote_block.find("span", class_="text").text
    author = quote_block.find("small", class_="author").text
    tag_list = [tag.text for tag in quote_block.find_all("a", class_="tag")]

    quotes.append(quote)
    authors.append(author)
    tags.append(", ".join(tag_list))

# Create DataFrame
df = pd.DataFrame({
    "Quote": quotes,
    "Author": authors,
    "Tags": tags
})

df.to_csv("quotes_dataset.csv", index=False)

print("Data scraping completed. Dataset saved as quotes_dataset.csv")
