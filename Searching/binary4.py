def binary_search(arr,key):
    left=0
    right=len(arr)-1
    while left < right:
        mid=(left+right)//2
        if key == mid:
            return mid
        elif key > mid:
            left=mid+1
        else:
            right=mid-1
    return -1

arr=[1,2,3,4,5,6]
print(binary_search(arr,4))