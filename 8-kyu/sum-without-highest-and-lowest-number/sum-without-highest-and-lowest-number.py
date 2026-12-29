def sum_array(arr):
    if arr is None or len(arr) <= 1:
        return 0
    
    arr.sort()
    arr = arr[1:-1]
    
    summ = 0
    for i in arr:
        summ += i
    
    return summ