import json

stock = {"book": 3, "pen": 10}
stock["bag"] = 2
stock["pen"] -= 4
print(stock.get("cup", 0), stock["pen"])
for name, count in stock.items():
    print(name, count)
text = json.dumps(stock, ensure_ascii=False)
loaded = json.loads(text)
print(text, loaded == stock)
print(sorted({"a", "b", "c"} - {"b"}))