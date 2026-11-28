def missing_items(master, stock):
    return master - stock

print(missing_items({"Pen", "Pencil", "Ruler"}, {"Pen"}))
print(missing_items({"A", "B"}, {"A", "B", "C"}))
