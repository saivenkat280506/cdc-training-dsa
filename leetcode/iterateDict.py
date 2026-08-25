l=[1,2,3,4,1,2]
d={}
for i in l:
  if i not in d:
    d[i]=1
  else:
    d[i]+=1
print(d)
for p,q in d.items():
  if(q>1):
    print(p,end=" ")
  if(q==1):
    print(p,end=" ")

'''
l = [1,2,3,4,1,2]
s= set()
for i in l:
    if i not in s:
        s.add(i)
print(list(s)) 
 '''  


'''
using dictionary
l=[1,2,3,4,1,2]
d={}
for i in l:
  if i not in d:
    d[i]=1
  else:
    d[i]+=1
print(d)
r=list(d.keys())
print(r)
'''