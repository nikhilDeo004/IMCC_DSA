def merge(left,right):
    i=0
    j=0
    result=[]
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        elif left[i]> right[j]:
            result.append(right[j])
            j+=1

        result.extend(left[i:])
        result.extend(right[j:])
        return result


def merge_sort(numbers):
    if len(numbers)<=1:
        return numbers
    middle=len(numbers)//2
    left=numbers[:middle]
    right=numbers[middle:]
    left=merge_sort(left)
    right=merge_sort(right)
    return merge(left,right)

arr=[40,10,30,20]
numbers=merge_sort(arr)

print(numbers)