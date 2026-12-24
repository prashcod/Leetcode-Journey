#Container with most water : 
# def Solution(height): 
#     Maxarea=0
#     for i in range(len(height)): 
#        for j in range(i+1 , len(height)): 
#             wt = j - i 
#             ht = min(height[i] , height[j])
#             area = ht * wt    
#             Maxarea = max(Maxarea , area)
#     return Maxarea   


#optimized apporach 
def Solution(height): 
   max_water = 0
   i = 0 
   j = len(height)-1
   while (i < j): 
      wt = j - i 
      ht = min(height[i] , height[j])
      Area = wt * ht 
      max_water = max(max_water , Area)
      if height[i] < height[j]: 
         i += 1
      else: 
         j -= 1 
   return max_water 
         
      

height = [1,8, 6, 2, 5 ,4 ,8 ,3 ,7]
ans = Solution(height)
print(ans)