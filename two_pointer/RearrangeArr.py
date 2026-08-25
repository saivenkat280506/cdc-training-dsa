n = int(input("enter n:"))
l = list(map(int, input("enter list:").split()))[:n]
l.sort()
r = []
p1 = 0
p2 = len(l) - 1
while p1 <= p2:
    if p1 == p2:
        r.append(l[p1])
    else:
        r.append(l[p1])
        r.append(l[p2])
    p1 += 1
    p2 -= 1
print(*r)
