# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxN):
            if node is None:
                return 0
            
            if node.val >= maxN:
                cnt = 1
            else:
                cnt = 0
            maxN = max(maxN, node.val)
            cnt += dfs(node.left, maxN)
            cnt += dfs(node.right, maxN)

            return cnt
        return dfs(root, root.val)