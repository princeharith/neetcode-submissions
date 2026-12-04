# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #dfs to the smallest node
        #from there, 
        self.kth_smallest = None
        self.counter = 0
        def dfs(node):
            if not node:
                return 
            dfs(node.left)
            self.counter += 1
            if self.counter == k:
                self.kth_smallest = node.val
            dfs(node.right)
        dfs(root)
        return self.kth_smallest
            
        