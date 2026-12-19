class RandomizedSet:
    def __init__(self):
        self.randomized_set = []
        self.val_to_index = {}

        [2]
        

    def insert(self, val: int) -> bool:
        if val in self.val_to_index:
            return False
        self.randomized_set.append(val)
        self.val_to_index[val] = len(self.randomized_set)-1
        return True
        
        
    def remove(self, val: int) -> bool:
        if val not in self.val_to_index:
            return False

        val2 = self.randomized_set[-1]
        idx2 = self.val_to_index[val2]

        original_index = self.val_to_index[val]

        self.val_to_index[val2] = original_index
        self.randomized_set[idx2], self.randomized_set[original_index] = self.randomized_set[original_index], self.randomized_set[idx2]
        
        del self.val_to_index[val]

        self.randomized_set.pop()
        return True



        

    def getRandom(self) -> int:
        i = random.randrange(len(self.randomized_set))
        return self.randomized_set[i]
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()