#write a program to search the element using linear search.
arr = [10, 20, 30, 40, 50]
target = 30
for i in range(len(arr)):
    if arr[i] == target:
        print("found", i)
        break
else:
        print("not found")


