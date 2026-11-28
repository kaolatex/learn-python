text = input("กรุณากรอกตัวเลข (คั่นด้วยช่องว่าง): ")
parts = text.split()
numbers = []
for p in parts:
    numbers.append(int(p))

even_nums = [x for x in numbers if x % 2 == 0]
print(even_nums)
