#Power of X : 
def Solution(x , n):  
  binform = n 
  ans = 1 
  if (n < 0):  
    x = 1/x 
    binform = -binform 
  
  while (binform > 0):  
    if (binform % 2 == 1): 
       ans *= x 
    x *= x 
    binform //= 2 #integer division 
  return ans


x = 2.100 
n = 3
ans = Solution(x , n)
print(ans)