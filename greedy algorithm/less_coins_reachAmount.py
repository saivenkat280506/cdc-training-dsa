def minimum_coins(amount,coins):
    coins.sort(reverse=True)
    c=0
    for coin in coins:
        while(amount>=coin):
            c=c+1
            amount=amount-coin
    return c

coins = [1,2,5,10,50,20,500,100,2000]
amount = 2753
d=minimum_coins(amount,coins)
print(d)