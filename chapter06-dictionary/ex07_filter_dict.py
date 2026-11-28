def filter_dict(prices):
    result = {}
    for item in prices:
        if prices[item] > 100:
            result[item] = prices[item]
    return result

print(filter_dict({"Fan": 500, "Pen": 20, "Lamp": 150}))
print(filter_dict({"Candy": 5, "Toy": 80}))
