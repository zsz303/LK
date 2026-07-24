from typing import List

"""
给定两个整数 n 和 k,返回范围 [1, n] 中所有可能的 k 个数的组合。
你可以按 任何顺序 返回答案。
"""

class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        nums = [i for i in range(1, n+1)]
        result = []
        def bactrack(path, start_index):
            if len(path) == k:
                # 复制path，避免后续修改path
                result.append(path[:])#path.copy()
                return
            for i in range(start_index, n):
                path.append(i)
                bactrack(path, i+1)
                # 绝对要还原状态 
                path.pop()
        bactrack([], 0)
        return result
