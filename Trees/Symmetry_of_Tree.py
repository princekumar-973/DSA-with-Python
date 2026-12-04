class Solution:
    def helper(self , l , r):
        
        if l is None and r is None:
            return True
        if l is None or r is None:
            return False
        if l.val != r.val:
            return False
            
        return (self.helper(l.left , r.right) and self.helper(l.right , r.left))
    
        
    def isSymmetric(self, root: TreeNode | None) -> bool:
        return self.helper(root.left , root.right)
    
    
    
#Time: \(O(N)\)
#Space: O(H), recursion stack.
    
    