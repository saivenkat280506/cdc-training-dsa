n= int(input("n:"))
l = list(map(int,input("arr:").split(" ")))[:n]
target = int(input("target:"))
d={p:abs(p-target) for p in l}
for p,q in d.items():
    if (q==max(d.values())):
       print(f"Element: {p}:Difference: {q}", end=" ")