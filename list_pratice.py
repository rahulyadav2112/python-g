data = [1,2,3,4,5]
print(data)
print(data[0])
print(data[2])
print(data[-1])
print(data[-2])
data[1] = 10
print(data)
print(data[0:3])
print(data[::-1])

data1 = [1,2,3,4,5,6,7,8]
data2 = [10,20,30,40,50,60,70,80]
datanew = data1 +data2
print(datanew)

list = [0]
new1 = [0]*10
print(new1)

list2 = [10,20,30,40,50,25]
found = False
for i in range(len(list2)):
    if list2[i] == 25:
        found = True
        break
if found == True:
    print("yes")
else:
    print("no")

list3 = [10,20,30,40,50,60]
for i in range(len(list3)):
    print(list3[i])


list4 = [10,20,30,40,50]
sum = 0
for i in range(len(list4)):
    sum = sum+list4[i]
print(sum)

list5 = [10,20,30,40,50,60]
sum = 0
for i in range(len(list5)):
    sum = sum+list5[i]
average = sum/len(list5)
print(sum)
print(average)

list6 = [10,20,30,40,5,6,7,8,9]
for i in range(len(list6)):
    if list6[i] % 2 == 0:
        print(list6[i])

datal = [10,20,0,30,40,-1,-2,0,-7,-7,0,0]
p_count = 0
n_count = 0
z_count = 0
for i in range(len(datal)):
    if datal[i] == 0 :
        z_count+=1
    elif datal[i] > 0:
        p_count+=1
    elif datal[i] < 0:
        n_count+=1
print(z_count)
print(n_count)
print(p_count)   

data10 = [10,20,30,44,68,79,90,78,55,67]
largest = data[0]
for i in range(len(data10)):
    if data10[i] > largest:
        largest = data10[i]
print(largest)

data11 = [10,20,30,40,50,60,70,40,50,30,40,50]
small = data11[0]
for i in range(len(data11)):
    if data11[i] < small:
        small = data11[i]
print(small)

data13 = [1,2,3,4,5,6,7,8,9]
square =[]
for i in range(len(data13)):
    n = data13[i]*data13[i]
    square.append(n)
print(square)

data15 = [10,20,30,40,50,60,2,3,4,5,6,7,8,9]
even = []
odd = []
for i in range(len(data15)):
    if data15[i] % 2== 0:
        even.append(data15[i])
    else:
        odd.append(data15[i])
print(even)
print(odd)

data16 = [1,2,3,4,5,6,7,8,9]
temp = data16[0]
data16[0] = data16[-1]
data16[-1] = temp
print(data16)

data16[0],data16[-1] = data16[-1],data16[0]
print(data16)

datan= [10,20,30,40,50]
datan.insert(2,99)
print(datan)