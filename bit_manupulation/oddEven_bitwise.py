a = int(input("a:"))
b = int(input("b:"))

#find odd or even using bitwise 
if a & b == 0:
    print("even")
else:
    print("odd")