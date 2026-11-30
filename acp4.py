def merge_sort(arr):
    # Base case: if the array has 1 or 0 elements, it's already sorted
    if len(arr) <= 1:
        return arr

    # Find the middle point to divide the array into two halves
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    # Recursively sort both halves
    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

    # Merge the sorted halves back together
    return merge(sorted_left, sorted_right)

def merge(left, right):
    sorted_result = []
    i = j = 0

    # Compare elements from both halves and append the smaller one
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_result.append(left[i])
            i += 1
        else:
            sorted_result.append(right[j])
            j += 1

    # Append any remaining elements
    sorted_result.extend(left[i:])
    sorted_result.extend(right[j:])

    return sorted_result

if __name__ == '__main__':
    arr = [12, 11, 13, 5, 6, 7]
    print("Original array:", arr)

    sorted_arr = merge_sort(arr)
    print("Sorted array is:", sorted_arr)