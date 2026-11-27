nums = [1,2,5,3,1,2]
max = nums[-1]
ans = []
ans.append(max)
for i in range(len(nums)-2,-1,-1):
    if nums[i] > max:
        ans.append(nums[i])
        maxi = nums[i]
ans.reverse()
print(ans)