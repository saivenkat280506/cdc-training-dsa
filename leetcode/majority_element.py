l=[1,2,3,4,1,2,2]
n= len(l)
d={}
for i in l:
  if i not in d:
    d[i]=1
  else:
    d[i]+=1
for p,q in d.items():
    if (q>n//2):
       print(p, end=" ")