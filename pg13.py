arr = [2,1,0,5,5,2]
for i in range(len(arr)-1):
    min = i
    for j in range(i+1,len(arr)):
        if arr[j] < arr[min]:
            min = j
    arr[min],arr[i]=arr[i],arr[min]
print(arr)
