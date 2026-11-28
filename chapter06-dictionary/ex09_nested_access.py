def get_city(employee):
    return employee["info"]["address"]["city"]

emp1 = {"id": 1, "info": {"name": "Joe", "address": {"city": "Bangkok"}}}
emp2 = {"id": 2, "info": {"name": "Aemy", "address": {"city": "Chonburi"}}}

print(get_city(emp1))
print(get_city(emp2))
