n = [10, 5, 20, 8, 20, 15]
max1 = n[0]
max2 = n[0]

for i in n:
    if i > max2:
        if i >= max1:
            max2 = max1
            max1 = i
        else:
            max2 = i

print(max2)
