data = [0,2,3,4,7,8,12,15]
target = 11
i = 0
j = len(data)-1
while i<j:
    if data[i] + data[j] == target:
        print("found number",data[i],data[j])
        break
    elif data[i] +data[j] > target:
        j-=1
    elif data[i] +data[j] < target:
        i+=1
print("index",i,j)