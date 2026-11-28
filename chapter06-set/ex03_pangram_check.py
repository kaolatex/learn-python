def is_pangram(text):
    alphabet = set("abcdefghijklmnopqrstuvwxyz")
    letters = set()
    for ch in text.lower():
        if ch in alphabet:
            letters.add(ch)
    return letters == alphabet

text = input("กรุณากรอกข้อความ: ")
print(is_pangram(text))
