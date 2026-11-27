# nums1 = [1, 2, 3, 4, 5]
# nums2 = [1, 2, 7]
#
# seen = nums1 + nums2
# c = set(seen)
#
# print(c.union(seen))

nums1 = [1,2,3,4,5]
nums2 = [1,2,7]
print(len(nums1))
print(len(nums2))
i = 0
j = 0
ans = []
while i < len(nums1) and j<len(nums2):
    if nums1[i] <= nums2[j]:
        if len(ans) == 0 or ans[-1] != nums1[i]:
            ans.append(nums1[i])
        i+=1
    else:
        if len(ans) == 0 or ans[-1] != nums2[j]:
            ans.append(nums2[j])
        j+=1
while i < len(nums1):
    if len(ans) == 0 or ans[-1] != nums1[i]:
        ans.append(nums1[i])
    i+=1
while j < len(nums2):
    if len(ans) == 0 or ans[-1] != nums2[j]:
        ans.append(nums2[j])
    j+=1
print(ans)
