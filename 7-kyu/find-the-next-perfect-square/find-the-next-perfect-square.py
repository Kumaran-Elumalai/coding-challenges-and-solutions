import math
def find_next_square(sq):
    root = math.sqrt(sq)
    if root == int(root):
        return (root+1)**2
    else:
        return -1