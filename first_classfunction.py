def test():
    print(15)

mylist = [10,11,12,test()]
print(mylist)
mylist2 = [10,11,12,test]
x = mylist2[-1]
x()