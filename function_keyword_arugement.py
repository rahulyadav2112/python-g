# def function(x,y):
#     print(x-y)
# function(10,5)
# function(5,10) # position arugemnet

def new(x,y):
    print("new",x,y)
new(10,10)           # position arugemnet
new(x = 10,y = 20)    # keyword arugement

def info(name,age):
    print(name,"ki age",age)
info(name = "rahul",age = 21)
info(age = 21,name= "rahul")
info(name = 21,age = "rahul")

def bill (item,price,qty):
    print(item,price,"*",qty,price*qty)
bill(qty = 3,price = 10,item = "pen")