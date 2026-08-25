'''
str1 = input("str1:").lower().split()
str2 = input("str2:").lower().split()
d1 = {}

for ch in str1:
    if ch not in d1:
        d1[ch] =1
    else:
        d1[ch]+=1
d2 = {}
for ch in str2:
    if ch not in d2:
        d2[ch] =1
    else:
        d2[ch]+=1

if len(d1) == len(d2):
    if d1.keys() == d2.keys():
        print("anagram")
    else:
        print("not anagram")
'''


'''
-----------------------------------approach 2-------------------------------------------
def anagram(s):
    r='
    for p in s:
        if(p!=" "):
        r=r+p
    d={}
    for p in r:
        if p not in d:
            d[p] =1
        else:
            d[p]=d[p]+1
    return d
s=input()
d1 = anagram(s)
s2 = input()
d2=anagram(s)
if(d1==d2):
    print("yes")
else:
    print("No")


-----------------------------------approach 3-------------------------------------------

s1=input()
r = [p for p in sq if (p!=" ")]
d.sort()
print(d)
if (r==d):
    print("yes")
else:
    print("No")
-----------------------------------approach 4-------------------------------------------
from collections import Counter
s1 = input().lower()
r=[p for p in s1 if(p!=" ")]
s2 = input().lower()
d=[p for p in s2 if (p!=" ")]
c1 =Counter(s1)
c2=Counter(s2)
print("yes") if (c1==c2) else print("No")


'''





