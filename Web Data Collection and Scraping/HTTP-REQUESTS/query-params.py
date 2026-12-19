import requests

# response = requests.get("https://jsonplaceholder.typicode.com/todos?completed=true&userId=1")

response = requests.get("https://jsonplaceholder.typicode.com/todos", params={"userId":1, "completed":"true"})

todo_list = response.json()
print(todo_list)

# print(todo_list[1]["title"])