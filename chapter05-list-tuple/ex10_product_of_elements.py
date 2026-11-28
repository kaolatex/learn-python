text = input("กรุณากรอกตัวเลข (คั่นด้วยช่องว่าง): ")
nums = []
for p in text.split():
    nums.append(int(p))

result = 1
for n in nums:
    result = result * n

print(result)
