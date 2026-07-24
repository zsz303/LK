from typing import Optional,List
#双端队列
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue=deque()
        queue.append(root)
        res=[]

    # 广度优先搜索
        if root is None:
            return res
        while queue:
            n=len(queue)
            cur_level=[]
            for i in range(n):
                node=queue.popleft()
                cur_level.append(node.val)
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)
            res.append(cur_level)
        
        return res
        
        # 广度优先搜索
        
        