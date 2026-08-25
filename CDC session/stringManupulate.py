n=(input("n="))
#n = user_input
for i in range(len(n)):
    for j in range(len(n)):
        if (j==len(n)-i-1):
            continue
        else:
            print(n[j],end='')
    print()

