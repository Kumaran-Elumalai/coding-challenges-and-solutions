def add_length(str_):
    str_ = str_.split()
    length_array = []
    
    for i in str_:
        length_array.append(i + " " + str(len(i)))
        
    return length_array
        