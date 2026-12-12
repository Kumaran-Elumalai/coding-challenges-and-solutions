def abbrev_name(name):
    name = name.upper().split()
    initials = ".".join(i[0] for i in name)
    return initials