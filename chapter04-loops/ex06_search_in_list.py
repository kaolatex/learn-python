numbers = [10, 20, 30, 40, 50]
target = int(input("กรุณากรอกตัวเลขที่ต้องการค้นหา: "))
found = False

for i in range(len(numbers)):
    if numbers[i] == target:
        print(f"Found at index {i}")
        found = True
        break

if not found:
    print("Not found")
