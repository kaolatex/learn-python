def has_duplicate(nums):
    if len(set(nums)) < len(nums):
        return True
    else:
        return False

print(has_duplicate([1, 2, 3, 4, 5]))
print(has_duplicate([1, 2, 3, 1]))
