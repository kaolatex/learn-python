def find_max(*args):
    max_num = args[0]
    for num in args:
        if num > max_num:
            max_num = num
    return max_num

print(find_max(1, 5, 3, 9, 2))
print(find_max(-10, -5, -20))
