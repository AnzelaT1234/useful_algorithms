"""
Compare elements to find the smallest then move this to the start of the list. Repeat for the next smallest.
Time Complexity: O(n^2)
"""

def swap(arr, i, j):

    temp = arr[i]
    arr[i] = arr[j]
    arr[j] = temp
    return arr

def selectionSort(arr):

    n = len(arr)
    for i in range(n):
        smallest = arr[i]
        smallest_i = i
        for j in range(i+1, n):
            if arr[j]<smallest:
                smallest = arr[j]
                smallest_i = j
        arr = swap(arr, i, smallest_i)

    return arr