s = input()
n = int(input())
d={}
for i in s.split():
    if i not in d:
        d[i] = 1
    else:
        d[i]+=1

for p,q in d.items():
    if (q>=n):
        print(p,end=' ')