def find_multiples(n, limit):
    return [i for i in range(n, limit+1) if i%n==0]
    