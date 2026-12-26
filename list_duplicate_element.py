data = [10,20,30,10,40,10,40]
dup = []
for i in range(0,len(data)):
    for j in range(i+1,len(data)):
        if data[i] == data[j]:
            dup.append(data[i])
print(dup)

data = [10,20,30,10,50,60,70,30,80]
for i in range(0,len(data)-1):
    for j in range(i+1,len(data)):
        if data[i] == data[j]:
         print(i,j)

data = [0,7,2,3,8,4,12,15]
target = 11
for i in range(0,len(data)):
    for j in range(i+1,len(data)):
        if data[i]+data[j] == target:
         print(data[i],data[j])
         