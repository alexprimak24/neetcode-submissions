# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        queue = deque()

        if root:
            queue.append(root)

        rightmost = []

        while queue:
            queueLen = len(queue)
            rightmost.append(queue[-1].val)
            for i in range(queueLen):
                node = queue.popleft()
                
                if node.left:
                    queue.append(node.left)   
                if node.right:
                    queue.append(node.right)
        return rightmost       