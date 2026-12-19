def remove_every_other(my_list):
    ls = []
    for i in range(len(my_list)):
        if i%2==0:
            ls.append(my_list[i])
    return ls
​