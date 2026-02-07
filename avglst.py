ml = [75,80,98,92,84,90,88,95,91,89]

count = 0

for i in ml:
    count += i


avg = count/len(ml)

print("the sum is ", count)
print("the average is ", avg)

ml.sort()

print("lowest mark is ", ml[0])

print("highest mark is ", ml[-1])