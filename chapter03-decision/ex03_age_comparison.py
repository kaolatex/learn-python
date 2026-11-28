age_a = int(input("กรุณากรอกอายุของ A: "))
age_b = int(input("กรุณากรอกอายุของ B: "))

if age_a > age_b:
    print("A is older than B")
elif age_b > age_a:
    print("B is older than A")
else:
    print("A and B are the same age")
