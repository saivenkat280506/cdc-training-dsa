n=int(input("n:"))
dp=[-1]*(n+1)
def feb(n):
    if n==0 or n==1 or n==2:
        return n
    elif dp[n]!=-1:
        return dp[n]
    dp[n]=feb(n-1)+feb(n-2)
    return dp[n]
t=feb(n)
print(t)



3













