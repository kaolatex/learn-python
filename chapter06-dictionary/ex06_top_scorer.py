def top_scorer(scores):
    top_name = ""
    top_score = 0
    first = True
    for name in scores:
        if first or scores[name] > top_score:
            top_score = scores[name]
            top_name = name
            first = False
    return top_name

print(top_scorer({"James": 90, "Ann": 95, "Mick": 88}))
print(top_scorer({"Cat": 50, "Dog": 40}))
