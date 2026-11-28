def unique_word_count(sentence):
    words = sentence.lower().split()
    unique_words = set(words)
    return len(unique_words)

sentence = input("กรุณากรอกประโยค: ")
print(unique_word_count(sentence))
