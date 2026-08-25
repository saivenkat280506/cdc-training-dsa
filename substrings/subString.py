s = "abcabcbb"
c=0
for i in range(len(s)):
    for j in range(i,len(s)):
        d = s[i:j+1]
        c=c+1
        print(d)
print(c)