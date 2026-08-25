s1="abcde"
s2="ace"
r=len(s1)
c=len(s2)
m=[[0]*(c+1) for p in range(r+1)]
print(m)
for i in range(1,r+1):
    for j in range(1,c+1):
        if(s1[i-1]==s2[j-1]):
            m[i][j]=1+m[i-1][j-1]
        else:
            m[i][j]=max(m[i][j-1],m[i-1][j]) 

print(m)
print(m[r][c])


'''
if(s1[i]==s2[j]):
    equal
    x=1, y=1 Equal
    m[1][1]=1+m[0][0]
    m[x][y]=1+m[x-1][y-1]
elif:
    not equal
    x=1, y=2 Equal
    m[1][2]=max(m[1][1],m[0][2])
    m[x][y]=max(m[x][y-1],m[x-1][y]) 
elif:
    equal
    x=3, y=2
    m[3][1]=1+m[2][1]
    x=1, y=1 Equal
    m[x][y]=1+m[x-1][y-1]  

elif:
    not equal
    x=3, y=3 Equal
    m[3][3]=max(m[3][2],m[2][3])
    m[x][y]=max(m[x][y-1],m[x-1][y]) 



'''