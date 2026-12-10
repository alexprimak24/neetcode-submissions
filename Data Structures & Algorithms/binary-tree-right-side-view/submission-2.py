# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        rightmost = []
        def dfs(node, debth):
            if not node:
                return
            if len(rightmost) == debth:
                rightmost.append(node.val)
            dfs(node.right,debth + 1)
            dfs(node.left,debth + 1)
        
        dfs(root, 0)
        return rightmost    