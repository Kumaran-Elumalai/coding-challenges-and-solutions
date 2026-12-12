def filter_list(l):
    'return a new list with the strings filtered out'
    integers_list = [i for i in l if isinstance(i,int)]            
    return integers_list