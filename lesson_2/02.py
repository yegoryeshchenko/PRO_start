import json

data = [
    {"name": "John", "age": 30, "city": "New York"},
    {"name": "Anna", "age": 25, "city": "Los Angeles"},
    {"name": "Peter", "age": 35, "city": "Chicago", "hobbies": ["reading", "traveling"]},
]

with open("data.json", "w") as f:
    json.dump(data, f, indent=4)


