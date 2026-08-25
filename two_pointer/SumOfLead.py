#approach 1
'''
n = int(input("enter n:"))
l = list(map(int, input("enter list:").split()))[:n]
s =0
s = s+l[-1]
for p in range(len(l) - 1):
    d=max(l[p+1:])
    if (l[p]>d):
        s=s+l[p]
print(s)
'''
#approach 2
'''
n = int(input("enter n:"))
l = list(map(int, input("enter list:").split()))[:n]
s=0
m = l[-1]
s=s+m
for p in range(len(l)-2,-1,-1):
    if(l[p]>m):
        s=s+l[p]
        m=l[p]
print(s)
'''



