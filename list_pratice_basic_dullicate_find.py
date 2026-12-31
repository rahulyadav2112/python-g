mylist = [10,20,30,"19",50,90]
print(type(mylist))
print(type(mylist[0]),type(mylist[3]))
for i in range(len(mylist)):
    if type(mylist[i]) is str:
        print(mylist[i],type(mylist[i]))


data1 = [10,20,30,40,50,"99",87]
i = 0
while i < len(data1):
    if type(data1[i]) is str:
        data1.pop(i)
    else:
        i+=1
    
print(data1)

data = [10,20,30,40,50,60]
for i in range(0,len(data)):
    for j in range(i+1,len(data)):
        print(data[i],data[j])
    print()

data2 = [10,20,30,40,50,60]
i = 0
j = 1
while j < len(data2):
    print(data[i],data[j])
    if j == len(data)-1:
        i = i+1
        j = i+1
        print()
        continue
    j+=1

data11 = [10,20,30,40,10,40,50,60,20,30,10]
dup = []
for i in range(0,len(data11)):
    for j in range(i+1,len(data11)):
        if data11[i] == data11[j]:
            dup.append(data11[i])
print(dup)

data12 = [10,20,30,40,10,40,50,60,20,30,10]
dup1 = []
i = 0
j = 1
while j < len(data12):
    if data12[i] == data12[j]:
        dup1.append(data12[i])
    if j == len(data12)-1:
        i = i+1
        j = i+1
        continue
    j+=1
print(dup1)


data13 = [10,20,30,40,10,40,50,60,20,30,10]
dup = []
for i in range(0,len(data13)):
    for j in range(i+1,len(data13)):
        if data13[i] == data13[j]:
            if data13[i] not in dup:
                dup.append(data13[i])
print(dup)