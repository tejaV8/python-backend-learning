import json

x = '{"name": "teja", "age": 20, "rno":"A9"}'

# parse x:
y = json.loads(x)

print(y["age"])



