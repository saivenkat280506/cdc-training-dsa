# bubble sort normal
arr = list(map(int,input("Enter the elements:").split(",")))
for i in range(len(arr)-1):
    for j in range(0, len(arr)-i-1):
        if (arr[j]>arr[j+1]):
            arr[j],arr[j+1]=arr[j+1],arr[j]
print("sorted:",arr)
