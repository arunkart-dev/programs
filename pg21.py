# arr = [1,2,3,4,5]
# for i in range(len(arr)-3):
#     for j in range(len(arr)-2):
#         print(i,j)

# nums = [3,5,4,3]
# count = 0
# for i in range(len(nums)):
#     for j in range(i+1,len(nums)):
#         if nums[i] == nums[j]:
#             count = nums[i]
# print(count)

nums = [1,2,3,4]
a = set(nums)
for i in a:
    print(i-1)
    break