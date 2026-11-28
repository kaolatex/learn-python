def same_letters(word1, word2):
    set1 = set(word1.lower())
    set2 = set(word2.lower())
    return set1 == set2

word1 = input("กรุณากรอกคำที่ 1: ")
word2 = input("กรุณากรอกคำที่ 2: ")
print(same_letters(word1, word2))
