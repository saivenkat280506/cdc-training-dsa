n= int(input("n="))
#n = user_input
for i in range(n):
    for j in range(n):
      if (i == n  //2 or j == n // 2):
          print('*',end=" ")
      else:
          print(" ",end=" ")
    print()