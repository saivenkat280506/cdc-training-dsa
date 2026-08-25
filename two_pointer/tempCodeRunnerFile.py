l = [1,2,-3,4,-5,6]
c=0
for i in range(len(l)):
    for j in range(i,len(l)):
        d = l[i:j+1]
        c=c+1
        print(d)
print(c)