#Design HashSet : 
class Hashset: 
   def __init__(self): 
      self.buckets = [list() for _ in range(15000)]
   def func(self , key): 
      return key % len(self.buckets)

   def add(self , key): 
      idx = self.func(key)
      if key not in self.buckets[idx]: 
            self.buckets[idx].append(key) 
   def remove(self, key): 
      idx = self.func(key)
      if key in self.buckets[idx]: 
          self.buckets[idx].remove(key)
   def contains(self , key): 
      idx = self.func(key)
      return key in self.buckets[idx]