def points(games):
    score  = 0
    for i in games:
        if i[0] > i[-1]:
            score += 3
        elif i[0] == i[-1]:
            score += 1
    return score