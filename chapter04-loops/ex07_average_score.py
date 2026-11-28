n = int(input("กรุณากรอกจำนวนนักเรียน: "))
total = 0

for i in range(1, n + 1):
    score = float(input(f"กรุณากรอกคะแนนนักเรียนคนที่ {i}: "))
    total = total + score

avg = total / n
print(f"Average: {avg}")
