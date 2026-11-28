text = input("กรุณากรอกตัวเลข (คั่นด้วยช่องว่าง): ")
parts = text.split()
nums = []
for p in parts:
    nums.append(int(p))

if len(nums) >= 2:
    temp = nums[0]
    nums[0] = nums[-1]
    nums[-1] = temp

print(nums)
