def total_price(amount, vat=7):
    total = amount + (amount * vat / 100)
    return total

print(total_price(100))
print(total_price(200, 10))
