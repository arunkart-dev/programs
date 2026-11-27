nums= [15,2,-2,8,1,7,10,23]
maxl = 0
for i in range(0,len(nums)):
    current_sum = 0
    count = 0
    for j in range(i,len(nums)):
        current_sum += nums[j]
        count+=1
        if current_sum == 0:
            maxl = max(maxl,count)
print(maxl)



