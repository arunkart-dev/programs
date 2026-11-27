arr = [1,1,0,1,1,1]
count = 0
ones = 0
for i in range(len(arr)):
    if arr[i] == 1:
        count += 1
        ones = max(ones,count)
    else:
        count = 0
print(ones)

