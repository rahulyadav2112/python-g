def square(n):
    return (n*n)

def cube (a,b):          # a = square memory b = 5
    print("a", a,"b",b)     # a() == square()
    print(a(b) *b)          # square (5) * b === 25*5
cube(square,5)