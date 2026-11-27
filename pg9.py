arr = [1,2,2,3,3,3]
count = 0
freq = {}
for i in arr:
    if i in freq:
        freq[i] +=1
    else:
        freq[i] = 1
print(freq)
first = float('-inf')
second = float('-inf')
first_element = -1
second_element = -1
for k,v in freq.items():
    if v > first:
        second = first
        second_element = first_element
        first = v
    elif v > second and v < first:
        second = v
print(second)

