from typing import Optional

class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        # If one child is missing, you must take the path of the existing child
        if not root.left:
            return 1 + self.minDepth(root.right)
        if not root.right:
            return 1 + self.minDepth(root.left)
        
        # If both children exist, take the shorter path
        return 1 + min(self.minDepth(root.left), self.minDepth(root.right))
