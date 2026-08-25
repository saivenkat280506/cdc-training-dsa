def robber(l):
    n=len(l)
    if(n==0):
        return 0
    if(n==1):
        return l[0]
    if (n==2):
        return max(l[0],l[1])
    dp=[0]*len(l)
    dp[0]=l[0]
    dp[1] = max(l[0],l[1])
    for p in range(2,len(l)):
        dp[p]=max(l[p]+dp[p-2],dp[p-1])
    return dp[n-1]

l=[2,7,3,1,4,2,1,8]
s=robber(l)
print(s)








'''l=[1,2,3,1]
n=len(l)
r=[0]*(n+2)
for p in range(n-1,-1,-1):
    r[p]=max(l[p]+r[p+2],r[p+1])
print(r)
print(r[0])'''










'''
nums= [1,2,3,1]
i=0 --> max(1+rob(2),rob(1))=max(1+3,3)=max(4,3)=4
i=1 --> max(2+rob(3),rob(2))=max(2+1,3)=max(3,3)=4
i=2 --> max(3+rob(4),rob(3))=max(3+0,1)=3
i=3 --> max(1+rob(5),rob(4))=max(1+0,0)=max(1,0)=1
'''