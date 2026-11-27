nums = [4,2,2,6,4]
k = 6
# count = 0
# for  i in range(len(nums)):
#     current_xor = 0
#     for j in range(i,len(nums)):
#         current_xor = current_xor^nums[j]
#         if current_xor == k:
#             count+=1
# print(count)

prev =0
count = 0
preMap = {0:1}
for num in nums:
    prev= prev^num
    needed = prev^k
    count+= preMap.get(needed,0)
    preMap[prev] = preMap.get(prev,0)+1
print(count)