def string_clean(s):
    """
    Function will return the cleaned string
    """
    s1 = ""
    for i in s:
        if i not in "12345667890":
            s1 = s1 + i
    return s1