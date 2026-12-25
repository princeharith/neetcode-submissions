class WordDictionary:

    def __init__(self):
        self.trie = dict()
        

    def addWord(self, word: str) -> None:
        curr = self.trie
        for char in word:
            if char not in curr:
                curr[char] = dict()
            curr = curr[char]
        curr["is_done"] = dict()
        

    def search(self, word: str) -> bool:
        def helper(curr, index):
            for i in range(index, len(word)):
                char = word[i]
                if char == '.':
                    for child in curr:
                        if helper(curr[child], i+1):
                            return True
                    return False 
                if char not in curr:
                    return False
                curr = curr[char]
            return "is_done" in curr
        
        return helper(self.trie, 0)
    



        
