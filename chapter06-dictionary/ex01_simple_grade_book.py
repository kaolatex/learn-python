def simple_grade_book(scores):
    grades = {}
    for name in scores:
        score = scores[name]
        if score >= 80:
            grades[name] = "A"
        elif score >= 70:
            grades[name] = "B"
        else:
            grades[name] = "C"
    return grades

print(simple_grade_book({"Alice": 85, "Bob": 72}))
print(simple_grade_book({"Joe": 65}))
