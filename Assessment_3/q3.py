#Write a program to accept array elements from user and perform following :
# a. Create bubble sort fun to sort given array 
# b. Create binary search function to search any element in dataset 

def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr) - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

n = int(input("Enter number of elements: "))
arr = []
for i in range(n):
    element = int(input("Enter element: "))
    arr.append(element)
print("Original array:", arr)
arr = bubble_sort(arr)
print("Sorted array:", arr)

target = int(input("Enter element to search: "))
index = binary_search(arr, target)

if index != -1:
    print("Element found at index", index)
else:
    print("Element not found")
