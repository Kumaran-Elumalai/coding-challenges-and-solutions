def say_hello(name, city, state):
    name_ = ""
    for i in name:
        name_ = name_ + " " + i
        
    return f"Hello,{name_}! Welcome to {city}, {state}!"
    