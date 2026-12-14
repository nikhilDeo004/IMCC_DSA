
# Function to divide the list and sort it
def merge_sort(numbers):

    # Base condition: A list with 0 or 1 element is already sorted
    if len(numbers) <= 1:
        return numbers

    # Find the middle index of the list
    middle = len(numbers) // 2

    # Take elements from beginning up to middle
    left = numbers[:middle]

    # Take elements from middle up to the end
    right = numbers[middle:]

    # Recursively divide and sort the left list
    left = merge_sort(left)

    # Recursively divide and sort the right list
    right = merge_sort(right)

    # Send both sorted lists to merge() for combining
    return merge(left, right)


# Function to combine two sorted lists
def merge(left, right):

    # Create an empty list to store sorted elements
    result = []

    # Pointer to track the current position in left list
    i = 0

    # Pointer to track the current position in right list
    j = 0

    # Continue while both lists have elements remaining
    while i < len(left) and j < len(right):

        # Compare the current elements of both lists
        if left[i] < right[j]:

            # If left element is smaller, add it to result
            result.append(left[i])

            # Move the left pointer to the next element
            i += 1

        else:

            # If right element is smaller or equal, add it
            result.append(right[j])

            # Move the right pointer to the next element
            j += 1

    # Add all remaining elements from the left list
    result.extend(left[i:])

    # Add all remaining elements from the right list
    result.extend(right[j:])

    # Return the completely sorted combined list
    return result


# Main program starts here

# Create an unsorted list
numbers = [38, 12, 27, 9, 43, 31, 18, 25]

# Display the original list
print("Original List:", numbers)

# Call merge_sort() and store its sorted result
sorted_list = merge_sort(numbers)

# Display the sorted list
print("Sorted List:", sorted_list)
