def is_spam(email, spam_words):
    words = set(email.lower().split())
    common = words & spam_words
    if len(common) > 0:
        return True
    else:
        return False

print(is_spam("get free money now", {"free", "win"}))
print(is_spam("hello how are you", {"free", "win"}))
