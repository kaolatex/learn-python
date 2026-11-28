def merge_scores(scores1, scores2):
    result = {}
    for name in scores1:
        result[name] = scores1[name]
    for name in scores2:
        if name in result:
            result[name] = result[name] + scores2[name]
        else:
            result[name] = scores2[name]
    return result

print(merge_scores({"A": 10}, {"A": 5, "B": 20}))
print(merge_scores({"X": 100}, {"Y": 200}))
