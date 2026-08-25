l = list(map(int,input().split()))
#using list approach
'''
print(l)
v = [True]*len(l)
for i in range(len(l) - 1):
    if(v[i]):
        c=1
        for j in range(i+1,len(l)):
            if(l[i] == l[j]):
                c=c+1
                v[j] = False
print(l[i],c)
'''

#using dict
d = {}
for p in l:
    if p not in d:
        d[p] = 1
    else:
        d[p] = d[p]+1
for p,q in d.items():
    print(p,q)