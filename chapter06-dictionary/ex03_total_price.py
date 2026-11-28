def total_price(prices, items):
    total = 0
    for item in items:
        if item in prices:
            total = total + prices[item]
    return total

print(total_price({"apple": 10, "orange": 5}, ["apple", "apple", "orange"]))
print(total_price({"bread": 20, "milk": 25}, ["milk"]))
