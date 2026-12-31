def arithmetic(a, b, operator):
    
    operator.lower()
    
    operations = {
       
        "add": add,
        "subtract" : subtract,
        "multiply" : multiply,
        "divide" : divide
    }
    
    return operations[operator](a,b)
    
    
def add(a,b):
    return a+b
​
def subtract(a,b):
    return a-b
​
def multiply(a,b):
    return a*b
​
def divide(a,b):
    return a/b