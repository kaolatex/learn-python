def filter_scores(scores, threshold):
    return list(filter(lambda s: s >= threshold, scores))

print(filter_scores([45, 80, 55, 30], 50))
print(filter_scores([10, 20], 50))
