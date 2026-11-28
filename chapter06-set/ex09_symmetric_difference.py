def symmetric_diff(set1, set2):
    return set1 ^ set2

print(symmetric_diff({1, 2, 3}, {3, 4, 5}))
print(symmetric_diff({10, 20}, {10, 20}))
