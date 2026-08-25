n = int(input("enter n:"))
l = list(map(int, input("enter list:").split()))[:n]
def maxProfit(self, l):
        j=1
        i=0
        p=0
        while(j<len(l)):
            m=l[j]-l[i]
            if(m>p):
                p=m
            if(l[j]<l[i]):
                i=j
            j=j+1
        print(p)

