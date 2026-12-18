def square_digits(num):
    num = str(num)
    res = ""
    for i in num:
        res += str(int(i)*int(i))
    return int(res)