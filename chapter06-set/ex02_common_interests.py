def common_interests(set1, set2):
    return set1 & set2

print(common_interests({"Read", "Game"}, {"Game", "Cook"}))
print(common_interests({"Run", "Swim"}, {"Cook", "Sleep"}))
