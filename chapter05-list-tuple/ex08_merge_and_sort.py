text1 = input("กรุณากรอกตัวเลขชุดที่ 1 (คั่นด้วยช่องว่าง): ")
list1 = []
for p in text1.split():
    list1.append(int(p))

text2 = input("กรุณากรอกตัวเลขชุดที่ 2 (คั่นด้วยช่องว่าง): ")
list2 = []
for p in text2.split():
    list2.append(int(p))

merged = list1 + list2
merged.sort(reverse=True)
print(merged)
