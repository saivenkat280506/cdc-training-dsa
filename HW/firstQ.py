#l= [1,0,2,0,3,0] here move zeros to end
l= [1,0,2,0,3,0]

left = 0
for r in range(len(l)):
    if l[r]:
        l[left],l[r] = l[r],l[left]
        left+=1 
print(l)       

    