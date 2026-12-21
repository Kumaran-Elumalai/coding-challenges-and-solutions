def reverse_list(l):
    rev = []
    for i in l:
        rev = [i] + rev
    return rev