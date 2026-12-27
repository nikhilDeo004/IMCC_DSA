def binary_search(arr,key):
    left=0
    right=len(arr)-1
    while left < right:
        mid=(left+right)//2
        if key == mid :
            print("Found")
            return
        elif key > arr[mid]:
            left=mid+1
        elif key < arr[mid]:
            right=mid-1
    return print("Not found")

arr=[4,4,6,2,2,4,6,7,0,4,4,]
print(binary_search(arr,8))