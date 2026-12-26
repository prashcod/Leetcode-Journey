
def maxProfit(prices): 
        mp = 0 
        bb = prices[0]
        for i in range(len(prices)): 
             if prices[i] >= bb: 
                mp = max(mp , prices[i]-bb)
             bb = min(bb , prices[i])
        return mp 

prices=[7,1,5,3,6,4]
ans = maxProfit(prices)
print(ans)