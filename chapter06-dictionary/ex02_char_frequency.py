def char_frequency(text):
    freq = {}
    for ch in text:
        if ch == " ":
            continue
        if ch in freq:
            freq[ch] = freq[ch] + 1
        else:
            freq[ch] = 1
    return freq

text = input("กรุณากรอกข้อความ: ")
print(char_frequency(text))
