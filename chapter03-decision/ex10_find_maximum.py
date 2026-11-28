a = int(input("กรุณากรอกตัวเลขที่ 1: "))
b = int(input("กรุณากรอกตัวเลขที่ 2: "))
c = int(input("กรุณากรอกตัวเลขที่ 3: "))

max_num = a
if b > max_num:
    max_num = b
if c > max_num:
    max_num = c

print(f"The maximum is {max_num}")
