# Sort the following data using merge sort algorithm [28,17,44,5,10,81,11]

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

numbers=[28,17,44,5,10,81,11]

sorted_list=merge_sort(numbers)

print(sorted_list)