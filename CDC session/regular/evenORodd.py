#write a program using ^ to check whether the given number is even or odd,without using modulo and & divison

num=int(input("Enter a number:"))
if num^1==num+1:
    print("Even")
else:
    print("Odd")
    