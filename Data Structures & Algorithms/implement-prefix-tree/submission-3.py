class PrefixTree:

    def __init__(self):
        self.tree = dict()
        # {
        #     d: {
        #         o: {
        #             g: {

        #             }
        #         }
        #     }
        # }
        

    def insert(self, word: str) -> None:
        curr = self.tree
        for char in word:
            if char not in curr:
                curr[char] = dict()
            curr = curr[char]
        curr["End"] = dict()



    def search(self, word: str) -> bool:
        curr = self.tree
        for char in word:
            if char not in curr:
                return False
            curr = curr[char]
        return "End" in curr
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.tree
        for char in prefix:
            if char not in curr:
                return False
            curr = curr[char]
        return True
        
        