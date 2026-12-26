data = [10,20,30,40,50]
for i in data:
    print(i,end=" ")
print()

data2 = [10,20,30,40,50]

for i in range(len(data2)):
    print("index :",i,"===>",data[i])

print()

data = [10,20,30,40,50,60]
for i in range(len(data)-1,-1,-1):
    print("index value ", "=== > ",i , "===>  " , data[i])