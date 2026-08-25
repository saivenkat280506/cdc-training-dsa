s= "loveleetcode"
d = {}

for ch in s:
    if ch not in d:
        d[ch] =1
    else:
        d[ch]+=1
for p,q in d.items():
    if(q==1):
        print(s.index(p))
    