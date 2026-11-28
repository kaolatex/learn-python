a = float(input("กรุณากรอกความยาวด้าน a: "))
b = float(input("กรุณากรอกความยาวด้าน b: "))
c = float(input("กรุณากรอกความยาวด้าน c: "))

if a == b and b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")
