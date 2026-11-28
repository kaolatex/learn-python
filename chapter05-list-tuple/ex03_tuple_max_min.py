text = input("กรุณากรอกตัวเลข (คั่นด้วยช่องว่าง): ")
parts = text.split()
temp_list = []
for p in parts:
    temp_list.append(int(p))

nums = tuple(temp_list)

max_val = nums[0]
min_val = nums[0]

for n in nums:
    if n > max_val:
        max_val = n
    if n < min_val:
        min_val = n

print(f"Max: {max_val}, Min: {min_val}")
