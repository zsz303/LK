# Definition for a binary tree node.
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node:TreeNode,min_limt,max_limt):
            if node is None:
                return True
            
            left_is_bst = dfs(node.left,min_limt,node.val)
            right_is_bst = dfs(node.right,node.val,max_limt)

            if left_is_bst and right_is_bst and min_limt<node.val<max_limt:
                return True
            return False
        
        return dfs(root,float('-inf'),float('inf'))


class Solution1:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node:TreeNode,min_limt,max_limt) -> bool:
            if node is None:
                return True    
            
            if node.val<=min_limt or node.val>=max_limt:
                return False
            return dfs(node.left,min_limt,node.val) and dfs(node.right,node.val,max_limt)
        return dfs(root,float('-inf'),float('inf'))


class Solution2:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        pre = float('-inf')
        def inorder(node:TreeNode) -> bool:
            if node is None:
                return True
            
            nonlocal pre

            if node.val<=pre:
                return False
            pre = node.val
            return inorder(node.right)
        return inorder(root)

