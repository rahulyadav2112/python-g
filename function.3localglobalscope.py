age = 18 # global scope use any where inside the function and ouside the function
def test(n): # local scope use only inside the function nit use outside the function
    print("local inside the function",n)
    print("global inside the funxtion",age)
test(10)
print("global outside the function",age)
# n is not acssed outside the function because its a local scope
