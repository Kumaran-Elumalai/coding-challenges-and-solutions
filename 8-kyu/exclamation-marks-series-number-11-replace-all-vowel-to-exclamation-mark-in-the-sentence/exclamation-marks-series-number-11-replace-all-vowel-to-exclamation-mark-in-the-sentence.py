def replace_exclamation(st):
    str_exclam = ""
    for i in st:
        if i in "aeiouAEIOU":
            str_exclam += "!"
        else:
            str_exclam += i
    return str_exclam
            