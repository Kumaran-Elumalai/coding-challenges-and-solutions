def are_you_playing_banjo(name):
    if name[0]=="R" or name[0]=="r": # Lets check if the first character is R or r
        return f"{name} plays banjo"
    else:
        return f"{name} does not play banjo"