# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        #we run dfs, pass in the biggest seen on this path
        #keep track of good node
        self.good_nodes = 0

        def dfs(node, biggest_seen):
            if not node:
                return 0
            if node.val >= biggest_seen:
                biggest_seen = node.val
                # self.good_nodes += 1
                return 1 + dfs(node.left, biggest_seen) + dfs(node.right, biggest_seen)
            
            return dfs(node.left, biggest_seen) + dfs(node.right, biggest_seen)
            
        
        res = dfs(root, float('-inf'))

        return res
            
        