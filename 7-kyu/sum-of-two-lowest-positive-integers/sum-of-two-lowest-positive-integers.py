def sum_two_smallest_numbers(numbers):
    numbers.sort()
    numbers = numbers[:2]
    
    summ = 0
    for i in numbers:
        summ = summ + i
        
    return summ