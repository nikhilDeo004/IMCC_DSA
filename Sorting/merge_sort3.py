def merge_sort(numbers):
    if len(numbers) <=1:
        return numbers
    middle=len(numbers)//2
    left=numbers[:middle]
    right=numbers[middle:]
    left=merge_sort(left)
    right=merge_sort(right)
    return merge(left,right)

def merge(left,right):
    result=[]
    i=0
    j=0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

numbers=[2,4,1,6,9,0,1,5,2,7,3]

sorted_list=merge_sort(numbers)

print(sorted_list)