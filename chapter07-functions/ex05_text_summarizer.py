def analyze_text(text):
    chars = 0
    for ch in text:
        if ch != " ":
            chars = chars + 1
    words = len(text.split())
    return {"chars": chars, "words": words}

print(analyze_text("Python is fun"))
print(analyze_text("Hello"))
