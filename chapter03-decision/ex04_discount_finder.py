price = int(input("กรุณากรอกยอดซื้อ (บาท): "))

if price >= 1000:
    total = price * 0.9
else:
    total = price

print(total)
