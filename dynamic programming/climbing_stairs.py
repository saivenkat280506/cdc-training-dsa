def feb(n):
    if n==0 or n==1:
        return n
    dp=[0]*(n+1)
    dp[1]=1
    dp[2]=2
    for p in range(3,n+1):
        dp[p]=dp[p-2]+dp[p-1]
    return dp[n]
n=int(input("n:"))
t=feb(n)
print(t)