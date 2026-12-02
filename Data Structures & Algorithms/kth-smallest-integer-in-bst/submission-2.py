# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = [None]
        curr_k = [0]
        def dfs(node):
            if node is None or curr_k[0] > k:
                return 

            dfs(node.left)
            curr_k[0] += 1
            if res[0] is None and curr_k[0] == k:
                res[0] = node.val
            dfs(node.right)
        dfs(root)
        return res[0]

