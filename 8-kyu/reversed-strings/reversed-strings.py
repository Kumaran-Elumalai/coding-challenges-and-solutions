def solution(string):
    rev = ""
    for i in string:
        rev = i + rev
    return rev