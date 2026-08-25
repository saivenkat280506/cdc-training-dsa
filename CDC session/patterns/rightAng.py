n= int(input("n="))
#n = user_input
for i in range(n):
    print('*',end=" ")
    for j in range(n-i-1):
        print('*',end=" ")
    print()
