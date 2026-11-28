def reverse_dict(data):
    result = {}
    for key in data:
        value = data[key]
        result[value] = key
    return result

print(reverse_dict({"a": 1, "b": 2}))
print(reverse_dict({"red": "#FF0000", "blue": "#0000FF"}))
