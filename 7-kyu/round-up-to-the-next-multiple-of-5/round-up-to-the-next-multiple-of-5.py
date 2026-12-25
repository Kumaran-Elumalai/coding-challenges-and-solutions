def round_to_next5(n):
    # We will use Rounding Up to the Nearest Multiple (Using Integer Division)
    # to round off to nearest multiple k we derive a formula
    # ((n+k-1)//k) * k
    # Here we gave k = 5 (rounding off to nearest 5)
    return ( (n+4) // 5 ) * 5