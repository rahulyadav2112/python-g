age = 18
def table(n):
    global age
    print("before", age)
    age = 22
    print("after" ,age)
table(4)
print("after function" ,age)