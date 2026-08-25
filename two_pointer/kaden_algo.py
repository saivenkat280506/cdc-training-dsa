nums  = [2,3,-8,7,-1,2,3]
CS = 0#current_sum
GS = float("-inf")#Global_sum

for num in nums:
    CS+=num
    if CS>GS:
        GS = CS
    if CS < 0:
        CS = 0
print(GS)
    


