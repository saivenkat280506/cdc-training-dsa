l = list(map(int,input().split()))
p1 = 0
p2 =len(l) - 1
while(p1<p2):
    l[p1],l[p2]=l[p2],l[p1]
    p1=p1+1
    p2=p2-1
print(*l)