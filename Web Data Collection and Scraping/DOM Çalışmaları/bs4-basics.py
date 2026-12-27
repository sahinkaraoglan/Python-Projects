from bs4 import BeautifulSoup

with open("movie.html") as file:
    html_doc = file.read()

obj = BeautifulSoup(html_doc, "html.parser")
sonuc = obj
sonuc = obj.title
sonuc = type(obj.title)
sonuc = obj.prettify()

sonuc = obj.title.name
sonuc = obj.title.string

sonuc = obj.body
sonuc = obj.body.h2
sonuc = obj.body.div

print(sonuc)