def printreverse(n):
    if n==0:
        return
    print(n)
    printreverse(n-1)
printreverse(10)