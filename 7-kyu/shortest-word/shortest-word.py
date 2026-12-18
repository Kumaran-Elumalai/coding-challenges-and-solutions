def find_short(s):
    s = s.split()
    l = 10000
    for i in s:
        if len(i)<l:
            l = len(i)
    return l # l: shortest word length