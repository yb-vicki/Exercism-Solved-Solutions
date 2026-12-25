def equilateral(sides):
    a = sides[0] 
    b = sides[1]
    c = sides[2]
    sides_true = a>0 and b>0 and c>0 
    triangle_true = a + b > c and b + c > a and a + c > b
    if sides_true and triangle_true:
        return a == b == c
    return False


def isosceles(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    sides_true = a>0 and b>0 and c>0 
    triangle_true = a + b > c and b + c > a and a + c > b
    if sides_true and triangle_true:
        
        return a == b != c or a != b == c or a != c == b or a == c != b or a == b == c
    return False

def scalene(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    sides_true = a>0 and b>0 and c>0 
    triangle_true = a + b > c and b + c > a and a + c > b
    if sides_true and triangle_true:
        return a != b != c != a
    return False