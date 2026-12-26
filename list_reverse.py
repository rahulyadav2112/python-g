data = [10,20,30,40,50,60]
newlist = []
for i in range(len(data)-1,-1,-1):
    newlist.append(data[i])
    print("index",i ,"element == ",data[i],newlist)

data = [10,20,30,"19",40,50]
for i in range(0,len(data)):
    if type(data[i] ) is str:
        print(data[i],type(data[i]))




data = [10,20,30,40,50,60,70]
for i in range(0,len(data)-1):
    for j in range(i+1,len(data)):
        print(i,j,data[i],data[j])
    print()