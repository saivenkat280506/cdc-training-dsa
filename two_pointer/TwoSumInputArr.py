l = [10,20,30,40,60]
target = 60
p1 = 0
p2 = len(l) -1
while (p1<p2):
    s = l[p1]+l[p2]
    if (s) == target:
        print([[p1+1], [p2+1]])
        break
    elif (s) < target:
        p1 += 1
    elif (s) > target:
        p2 -= 1


    
        
