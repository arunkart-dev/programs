import copy
print("Shallow copy for this no import needed ")
#before copy
a = [10,20,30]
b=a
b[0] = 100
print(b)
print(a)
#after copy
a = [20,30,40]
b =a.copy()
b[0] = 100
print(a)
print(b)

c =[[10,20],[40,50]]
d = copy.deepcopy(a)
print("Before change : ")
print("c : ",c)
print("d : ",d)
c[0][0] = 100
print("After change : ")
print("c : ",c)
print("d : ",d)


