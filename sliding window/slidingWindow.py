l = [1,-2,3,-4,5,-6,7]
k = 3
m = float("-inf")
s = 0
s = sum(l[0:k])
m = max(s,m)

for p in range(1,len(l)-k+1):
    s=s-l[p-1]
    s=s+l[k+p-1]
    m=max(s,m)
print(m)