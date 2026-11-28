def unique_names(names):
    unique = set(names)
    result = sorted(unique)
    return result

print(unique_names(["John", "Jane", "John", "Doe"]))
print(unique_names(["Apple", "Banana", "Apple"]))
