def position(letter):
    alphabets = "abcdefghijklmnopqrstuvwxyz"
    pos = 0
    for char in alphabets: 
        pos += 1
        if char ==letter:
            return f"Position of alphabet: {pos}"
    return "Invalid character"