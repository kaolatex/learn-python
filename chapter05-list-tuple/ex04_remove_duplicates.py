text = input("กรุณากรอกข้อมูล (คั่นด้วยช่องว่าง): ")
items = text.split()

result = []
for item in items:
    if item not in result:
        result.append(item)

print(result)
