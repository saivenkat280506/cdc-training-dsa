def max_profit(d,p):
    md=max(d)
    jobs=list(zip(p,d))
    jobs.sort(key=lambda x:x[0], reverse=True)
    print(jobs)
    slots=[False]*(md+1)
    profit=0
    for job in jobs:
        pr,de =job
        for p in range(de,0,-1):
            if (not slots[p]):
                slots[p]=True
                profit=profit+pr
                break            
    return profit
#[(2,100),(1,27),(1,25),(1,19),(3,15)]
d=[2,1,2,1,3]
p=[100,19,27,25,15]
print(max_profit(d,p))




'''
input:deadline:[2,1,1,1,3]; profit=[100,19,27,25,15]
'''