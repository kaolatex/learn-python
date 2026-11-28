def phonebook_lookup(phonebook, name):
    return phonebook.get(name, "Not Found")

print(phonebook_lookup({"Mom": "081", "Dad": "082"}, "Mom"))
print(phonebook_lookup({"Mom": "081"}, "Sister"))
