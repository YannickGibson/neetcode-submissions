# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        res = [None]

        def dfs(node) -> int:
            if node == None:
                return 0
            ret = 0
            if dfs(node.right) == 1:  # allow left to return only single val
                ret += 1
            if dfs(node.left) == 1:  # allow left to return only single val
                ret += 1
            if node == p or node == q:
                ret += 1
            # Re-update res
            if ret == 2:
                res[0] = node
            return ret
        
        dfs(root)
        return res[0]