def position(letter):
    alphabets = "abcdefghijklmnopqrstuvwxyz"
    pos = 1
    for char in alphabets: 
        if char ==letter:
            return f"Position of alphabet: {pos}"
        pos = pos + 1
    return "Invalid character"