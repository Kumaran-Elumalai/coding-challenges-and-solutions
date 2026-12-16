def fake_bin(x):
    bin = ""
    for i in x:
        if i < "5":
            bin = bin + "0"
        else:
            bin = bin + '1'
    return bin