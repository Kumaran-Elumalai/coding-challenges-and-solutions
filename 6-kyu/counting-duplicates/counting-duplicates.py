def duplicate_count(text):
    text1 = text.lower()
    count = 0
    for i in set(text1):
        if text1.count(i) > 1:
            count = count + 1
    return count
     