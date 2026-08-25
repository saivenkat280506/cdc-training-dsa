s= "abeaicaidao"
d={}
for ch in s:
    if ch in "aeiouAEIOU":
        if ch not in d:
            d[ch] =1
        else:
            d[ch]+=1
for p,q in d.items():
    if (q==max(d.values())):
        print("most frequent vowel:",p)
    #print(f"{p}->{q}")

'''
s=input()
d={}
for ch in s:
    if ch in "aeiouAEIOU":
        if ch not in d:
            d[ch] =1
        else:
            d[ch]+=1
m=float("-inf")
for p,q in d.items():
    if(q>m):
        m=q
        ch=p

'''
