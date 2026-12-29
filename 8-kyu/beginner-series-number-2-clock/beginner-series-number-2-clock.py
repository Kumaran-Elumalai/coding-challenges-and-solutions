def past(h, m, s):
    # 1 second = 1000 seconds
    return (h * 60 * 60 * 1000) + (m * 60 * 1000) +(s * 1000)