n = [12, 5, 30, 8, 2, 19]
a = n[0]
b = n[0]

for i in n:
    if a < i:
        a = i
    elif b > i:
        b = i

print("Smallest:", b)
print("Largest:", a)
