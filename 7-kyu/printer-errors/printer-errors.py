def printer_error(s):
    denominator = len(s)
    numerator = 0
    for i in s:
        if i > "m":
            numerator=numerator+1
    return f"{numerator}/{denominator}"