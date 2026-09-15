"""
Repeatedly swap adjacent elements if they are in the wrong order.
Time Complexity: O(n^2)
"""

def swap(arr, i, j):
    temp = arr[i]
    arr[i] = arr[j]
    arr[j] = temp
    return arr

def bubbleSort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j]>arr[j+1]:
                arr = swap(arr, j, j+1)
            
    return arr
