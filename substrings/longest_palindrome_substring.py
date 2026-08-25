s = input()
r=''
m=0
for i in range(len(s)):
    for j in range(i,len(s)):
        d=s[i:j:1]
        if(d==d[::-1]):
            if(len(d)>m):
                t=len(d)
                m=max(t,m)
                r=d
print(m)
print(r)



'''
r = ''
def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left+1:right]
s = input()
for p in range(len(s)):
    odd=expand(p, p-1)      
    even = expand(p, p + 1)  
    if (len(odd)>len(r)):
        r=odd
    if(len(even)>len(r)):
        r=even
print(r)
'''