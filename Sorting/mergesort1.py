def merge_sort(numbers):
    if len(numbers) < 1:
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
        if left[i]<right[i]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Create an unsorted list
numbers = [38, 12, 27, 9, 43, 31, 18, 25]

# Display the original list
print("Original List:", numbers)

# Call merge_sort() and store its sorted result
sorted_list = merge_sort(numbers)

# Display the sorted list
print("Sorted List:", sorted_list)

