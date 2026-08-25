s = input("enter string:")
x = input("enter value to get replaced:")

d={}
for i in s:
    if i not in d:
        d[i] = 1
    else:
        d[i]+=1
l =[]
for p,q in d.items():
    if(q==max(d.values())):
        l.append(p)
l.sort()
d=s.replace(l[0],x)
print(d)