def selection(event):
    event.sort(key=lambda x:x[1])
    c=1
    et=event[0][1]
    for p in range(1,len(event)):
        s=event[p][0]
        if(s>et):
            c=c+1
            et=event[p][1]
        else:
            overlap  = s
            
    return overlap

s=[1,3,0,5,8,5]
e=[2,4,6,7,9,9]
event=list(zip(s,e))
d=selection(event)
print(d)