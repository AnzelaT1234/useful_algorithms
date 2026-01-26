
def merge(a, b):
    c = []

    while (a and b):
        if (a[0]>b[0]):
            c.append(b[0])
            b.pop(0)
        else:
            c.append(a[0])
            a.pop(0)

    while a:
        c.append(a[0])
        a.pop(0)
    while b:
        c.append(b[0])
        b.pop(0)

    return c

def mergeSort(arr):
    n = len(arr)
    if (n<=1):
        return arr
    
    a = arr[:n//2]
    b = arr[n//2:]

    a = mergeSort(a)
    b = mergeSort(b)

    return merge(a,b)