#Design Hashmap 
class ListNode: 
  def __init__(self,key=-1 , val=-1 , next=None): 
      self.key = key 
      self.val= val 
      self.next = next 

class HashMap: 
   def __init__(self , key , val): 
      self.buckets = [ListNode for _ in range(1000)]
   def Hash(self , key ): #This is my hashfunction tho : 
      return  key % len(self.buckets)
   def put(self, key , val):  
      curr =self.buckets[self.Hash(key)]
      while curr.next: 
        if curr.next.key == key: 
          curr.next.val = val 
          return 
      curr = curr.next 
      curr.next = ListNode(key , val) #make the value 
   def get(self , key ): 
      curr = self.buckets[self.Hash(key)].next 
      while curr: 
         if curr.key == key: 
            return curr.val 
         curr = curr.next 
      return -1 
   def remove(self , key): 
      curr = self.buckets[self.Hash(key)]
      while curr and curr.next: 
         if curr.next.key == key: 
             curr.next = curr.next.next
             return 
         curr = curr.next 
         
      
          
         
         