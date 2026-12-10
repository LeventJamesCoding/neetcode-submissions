# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        thestack = []
        
        def dfs(current_node, lca_stack):
            if not current_node:
                return
                
            if self.includes(current_node, p) and self.includes(current_node, q):
                lca_stack.append(current_node)

            dfs(current_node.left, lca_stack)
            dfs(current_node.right, lca_stack)

        dfs(root, thestack)
        
        return thestack[-1] if thestack else None

    def includes(self, node: 'TreeNode', target: 'TreeNode') -> bool:
        """
        Returns True if the 'target' node exists in the tree rooted at 'node', 
        otherwise returns False.
        """
        if not node:
            return False
            
        # FIX: Compare node values instead of memory references.
        # This prevents issues when testing with dynamically created TreeNodes.
        if node.val == target.val:
            return True
            
        return self.includes(node.left, target) or self.includes(node.right, target)