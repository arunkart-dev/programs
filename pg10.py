arr = [1,2,2,3,3,3]
freq = {}
for i in arr:
    if i in freq:
        freq[i] +=1
    else:
        freq[i] = 1
max = float('-inf')
largest = 0
for k,v in freq.items():
    if v>max:
        max = v
        largest = max
min = float('inf')
small = 0
for k,v in freq.items():
    if v<min:
        min = v
        small = min
print(small)
print(largest)
add = largest + small
print("Final : ",add)