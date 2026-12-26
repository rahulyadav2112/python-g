data = [10,20,30,40,50]
print("before append",data)

data.append(19.99)
print("after appned",data)

data.extend("hello")
print("after extend with string ====>",data)

data.extend(["hey"])
print("after extend with list ====>",data)