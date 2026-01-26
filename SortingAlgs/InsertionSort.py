"""
Insertion Sort
Iterate through each element and insert it into the correct position
Time Complexity (worst case): O(n^2); When iterating through an unsorted array
Space Complexity: O(1); since we're sorting in place, we are only using a constant amount of extra space
"""

def swap(arr, i, j):
    temp = arr[i]
    arr[i] = arr[j]
    arr[j] = temp

def sort(arr):

    for i in range(1, len(arr)):
        j=i
        while (j>0 and arr[j-1]>arr[j]):
            swap(arr, j-1, j)
            j-=1
    
