def find_average(numbers):
    if numbers == []:
        return 0
    else:
        summ = 0
        for i in numbers:
            summ += i
        return summ/len(numbers)