def lengthOfLIS(self, l):
    s=input().split()
    dp=[1]*len(l)
    for i in range(1,len(l)):
        for j in range(0,i):
            if(l[j]<l[i]):
                dp[i]=max(dp[j]+1, dp[i])
    return max(dp)













