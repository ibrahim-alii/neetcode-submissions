class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        curr = root
        
        while curr:
            # Both nodes are in the right subtree
            if p.val > curr.val and q.val > curr.val:
                curr = curr.right
            # Both nodes are in the left subtree
            elif p.val < curr.val and q.val < curr.val:
                curr = curr.left
            # We found the split point (or curr is equal to p or q)
            else:
                return curr