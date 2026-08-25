def quicksort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[0]
        left = [x for x in arr[1:] if x < pivot]   
        right = [x for x in arr[1:] if x >= pivot] 
        return quicksort(left) + [pivot] + quicksort(right)


arr = list(map(int, input("Enter numbers separated by commas: ").split(",")))
print("Sorted array:", quicksort(arr))
