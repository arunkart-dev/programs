a = [4,2,1,9.5,7]
for i in range(1,len(a)):
    cur = a[i]
    j = i-1
    while j>=0 and cur<a[j]:
        a[j+1] = a[j]
        j-=1
    a[j+1] = cur
print(a)