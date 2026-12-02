# HackerRank: Sparse Arrays
# Counts how many times each query string appears in stringList.

def matchingStrings(stringList, queries):
    a = dict.fromkeys(queries, 0)

    for i in stringList:
        if i in a:
            a[i] += 1

    b = []
    for i in queries:
        b.append(a[i])

    return b
