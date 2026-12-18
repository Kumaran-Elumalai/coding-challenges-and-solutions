def duplicate_encode(word):
    word = word.lower()
    s = ""
    for i in word:
        if word.count(i)<=1:
            s = s + "("
        else:
            s = s + ")"
    return s