s = input()
m=0
seen = set()
l=0
for r in range(len(s)):
        while s[r] in seen:
            seen.remove(s[l])
            l+=1
        seen.add(s[r])
        t=r-l+1
        m=max(t,m)
print(m)

'''s = input()
m=0
for i in range(len(s)):
    seen=set()
    for j in range(i,len(s)):
        if s[j] in seen:
            break
        seen.add(s[j])
        l=j-i+1
        m=max(l,m) 
print(m)'''



















'''n= int(input("n:"))
l = list(map(int,input("arr:").split(" ")))[:n]
target = int(input("target:"))
d={p:abs(p-target) for p in l}
for p,q in d.items():
    if (q==max(d.values())):
       print(f"Element: {p}:Difference: {q}", end=" ")'''