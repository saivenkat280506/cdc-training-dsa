#binary to decimal
'''n = int(input("num:"))
b=1
s=0
while(n!=0):
    r = n%10
    s=s+r*b
    n=n//10
    b=b*2
print(s)'''

#decimal to binary
'''n = int(input("num:"))
s=""
while(n!=0):
    r = n%2
    s=str(r)+s
    n=n//2 
print(s)'''

#write a program to check if the number is the power of 2 or not

'''
n=int(input())
if (n!=0 and (n&n-1)==0):
    print("yes")
else:
    print("no)
'''

#write a program to set position 1
'''
n=int(input())
pos=int(input())
d=n^(1<<pos)
print(d)
print(bin(d))
'''

#toggle operation 

'''n=int(input())
print(bin(n))
pos=int(input())
d=n&~(1<<pos)
print(bin(d))'''

