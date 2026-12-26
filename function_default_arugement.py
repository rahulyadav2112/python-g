def test(x,y = 15):
    print(x,y)
test(10)
test(10,400)

def greet(name = "student"):
    print("welcome",name)
greet()
greet("rahul")

def country(desh = "india"):
    print("i live in ",desh)
country("usa")
country("canada")
country()

def power(num,p = 2):
    print(num**p)
power(5)
power(5,3)

def bill(price,qty = 1):
    print("total bill is",price*qty)
bill(100)
bill(100,5)

def student(name,course = "bca",year = 1):
    print(name,course,year)
student("rahul")
student("rahul","mca")
student("rahul","mca",2)
student("rahul","bca",3)