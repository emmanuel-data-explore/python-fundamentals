"""
11 - Basic Data Structures and Algorithms
-----------------------------------------
Stack, Queue, Binary Search, and Bubble Sort made crazy simple.
Run: python 11_basic_dsa.py
"""

from collections import deque

stack = []
stack.append("Page 1")
stack.append("Page 2")
print("Stack pop (LIFO):", stack.pop())

queue = deque(["User A", "User B", "User C"])
print("Queue pop (FIFO):", queue.popleft())

def binary_search(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

sorted_nums = [10, 20, 30, 40, 50, 60]
print("Binary Search 40 at index:", binary_search(sorted_nums, 40))

def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

unsorted = [64, 25, 12, 22, 11]
print("Bubble Sorted:", bubble_sort(unsorted))
