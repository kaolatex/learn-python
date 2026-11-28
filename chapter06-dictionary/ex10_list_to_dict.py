def list_to_dict(pairs):
    result = {}
    for key, value in pairs:
        result[key] = value
    return result

print(list_to_dict([("apple", 3), ("banana", 5)]))
print(list_to_dict([("id", 101), ("status", "active")]))
