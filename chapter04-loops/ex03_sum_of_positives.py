total = 0

while True:
    num = int(input("กรุณากรอกตัวเลข (กรอกเลขลบเพื่อหยุด): "))
    if num < 0:
        break
    total = total + num

print(f"Total sum: {total}")
