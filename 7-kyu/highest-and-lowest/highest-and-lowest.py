def high_and_low(numbers):
    numbers = numbers.split()
    low = int(numbers[0])
    high = int(numbers[0])
    
    for i in numbers:
        if int(i) < low:
            low = int(i)
        if int(i) > high:
            high = int(i)
    return str(high) + " " + str(low)