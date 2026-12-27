import requests
import json

# response = requests.get("https://jsonplaceholder.typicode.com/todos/2")
response = requests.get("https://example.com")

print("status code:", response.status_code) #200

if response.ok:
    print("istek başarılı")
else:
    print("bir hata oluştu", response.status_code)

print("headers:", response.headers)

content_type = response.headers["Content-Type"]

with open("sayfa.html", "w", encoding="utf-8") as file:
    file.write(response.text)

# data = response.json()
data = response.text
print(data)

# print(content_type)