def celsius_to_fahrenheit(temps):
    return list(map(lambda c: (c * (9 / 5)) + 32, temps))

print(celsius_to_fahrenheit([0, 10, 20]))
print(celsius_to_fahrenheit([30]))
