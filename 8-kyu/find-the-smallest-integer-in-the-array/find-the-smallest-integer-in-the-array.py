def find_smallest_int(arr):
    mini = arr[0]
    for i in arr:
        if i < mini:
            mini = i
    return mini