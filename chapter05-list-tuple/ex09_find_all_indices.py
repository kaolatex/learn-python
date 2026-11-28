text = input("กรุณากรอกข้อมูลในลิสต์ (คั่นด้วยช่องว่าง): ")
data = text.split()
target = input("กรุณากรอกค่าที่ต้องการค้นหา: ")

indices = []
for i in range(len(data)):
    if data[i] == target:
        indices.append(i)

print(f"Indices: {indices}")
