def analyze_list(numbers):
    min_val = numbers[0]
    max_val = numbers[0]
    total = 0

    for num in numbers:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num
        total = total + num

    avg = total / len(numbers)
    return min_val, max_val, avg

print(analyze_list([10, 20, 30]))
print(analyze_list([1, 2, 3, 4, 5]))
