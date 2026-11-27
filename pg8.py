arr = [1,2,3,4,5]
l = 0
r = 1
ans =  True
while r < len(arr):
    if arr[l] > arr[r]:
        ans = False
        break
    else:
        l+=1
        r+=1
print(ans)