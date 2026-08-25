
a = []
b = []
n = input("Enter:").split()
for i in range(len(n)):
    a.append((n[i]))
m = input("Enter:").split()
for i in range(len(m)):
    b.append((m[i]))
a.sort()
b.sort(key=len)
print(a)
print(b)