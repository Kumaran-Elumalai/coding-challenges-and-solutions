def accum(st):
    res = ""
    for i,j in enumerate(st):
        res = res + (((i+1))*j).title()
        if i < len(st)-1:
            res = res + "-"
    return res