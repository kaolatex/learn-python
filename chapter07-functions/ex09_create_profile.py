def create_profile(name, **kwargs):
    parts = []
    for key, value in kwargs.items():
        parts.append(f"{key}={value}")
    details = ", ".join(parts)
    return f"{name}: {details}"

print(create_profile("Alice", role="Dev", dept="IT"))
print(create_profile("Bob", status="Active"))
