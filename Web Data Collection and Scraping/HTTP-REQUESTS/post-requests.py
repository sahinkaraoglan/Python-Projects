import requests

response = requests.post("https://jsonplaceholder.typicode.com/posts", data={
    "title": "foo",
    "body": "bar",
    "userId":1,
})

sonuc = response
sonuc = response.text
sonuc = response.json()
sonuc = response.headers
print(sonuc)