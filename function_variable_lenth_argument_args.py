def marks(*subject):
    print(subject,type(subject),sum(subject))
marks(10,20,30,40)
marks(10,20,30,40,50)
marks()

def add(*num):
    total = 0
    for i in num:
        total = total+i
    print(total)
add(10,20)
add(10,20,30)
add(5)
add()

def show(*name):
    print(name)
show("rahul","aman")


def count(*num):
    print(len(num))
count(10,20,30,40)

def name(*n):
    for i in n:
        print(i)
name("rahul","a","b")

def add(*num):
    print(sum(num))
add(10,20,40)

def add1 (*num):
    sum = 0
    for i in num:
        sum = sum+i
    print(sum)
add1(10,20,40)


def even(*num):
    for i in num:
        if i % 2 == 0:
            print(i)
even(1,2,3,4,5,6,7,8,9)


def studentdetails(*marks,id,name,fee):
    print(f"id is{id},name is {name},fee is{fee}")
    print("marks are",marks)
studentdetails(10,20,id = 1,name = "rahul",fee = 1000)

def bill(*price,customer):
    sum = 0
    for i in price:
        sum = sum+i
    print("total bill is",sum,customer)
bill(10,20,30,customer = "rahul")

def employee(*skills,name,salary):
    print("name is ", name, "salary is ",salary, "skills are ",skills)
employee("pyhton","java",name = "rahul",salary = 10000)

def result(*marks,name):
    sum= 0 
    for i in marks:
        sum = sum+i
    print("total marks are ",sum,"name is ",name)
    average = sum/len(marks)
    print("average marks are",average)
result(10,20,30,40,50,60,name = "rahul")

def team(*players,captain):
    print("captain is ",captain)
    for i in players:
        print(i)
    print(len(players))
team("mohhit","sonu","monu","tonu","sahu",captain = "rahul")
