def bubs(arr):
    for i in range (len(arr)):
        for j in range (len(arr)-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr

arr=[3,1,4,77,88,3,00,11]
print(bubs(arr))