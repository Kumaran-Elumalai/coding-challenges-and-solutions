def points(games):
    score  = 0
    
    for i in games:
        x,y = i.split(":")
        
        if int(x) > int(y):
            score += 3
        elif int(x) == int(y):
            score += 1
            
    return score