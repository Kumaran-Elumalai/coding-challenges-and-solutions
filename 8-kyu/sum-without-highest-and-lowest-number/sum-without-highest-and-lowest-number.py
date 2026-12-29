def sum_array(arr):
    if not arr or len(arr) == 1:
        return 0
    
    arr.sort()
    arr.pop(0)  
    arr.pop(-1)
    
    summ = 0
    for i in arr:
        summ = summ + i
    return summ
    