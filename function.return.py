def test (n):
    print(n+3)
z = test(50)
print("z :",z)

def test(n):
    print(n+5)
    return "rahul"
z = test(50)
print("z :",z)


def test(n):
    if n % 2 == 0:
        return True
    else:
        return False
z = test(4)
if z == True:
    print("even")
else:
    print("odd")