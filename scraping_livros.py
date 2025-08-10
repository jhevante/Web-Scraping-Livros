import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "http://books.toscrape.com/catalogue/category/books_1/index.html"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

livros = []
for item in soup.find_all("article", class_="product_pod"):
    titulo = item.h3.a["title"]
    preco = item.find("p", class_="price_color").text
    livros.append({"Título": titulo, "Preço": preco})

df = pd.DataFrame(livros)
print(df.head())
df.to_csv("livros.csv", index=False)