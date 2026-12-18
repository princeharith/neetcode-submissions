class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        visited = set()

        def backtrack(r, c, index):
            if index == len(word):
                return True
            if (r,c) in visited or r < 0 or r >= len(board) or c < 0 or c >= len(board[0]):
                return False
            if board[r][c] != word[index]:
                return False
            visited.add((r,c))
            word_in_grid = False
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if backtrack(nr, nc, index+1):
                    word_in_grid = True
                    break
            visited.remove((r,c))
            return word_in_grid
     
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                if backtrack(r,c,0):
                    return True
        return False


        