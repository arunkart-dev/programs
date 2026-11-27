arr = [1,1,2]
duplicates = []
for i in arr:
    if i not in duplicates:
        duplicates.append(i)
print(duplicates)