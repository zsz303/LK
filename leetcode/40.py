from typing import List

"""
给定一个候选人编号的集合 candidates 和一个目标数 target ，
找出 candidates 中所有可以使数字和为 target 的组合。
candidates 中的每个数字在每个组合中只能使用 一次 。
注意：解集不能包含重复的组合。 
"""

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        candidates.sort()
        def dfs(path, start_index):
            if sum(path) == target:
                res.append(path.copy())
                return
            if sum(path) > target:
                return
            for i in range(start_index, len(candidates)):
                if i > start_index and candidates[i] == candidates[i-1]:
                    continue
                
                path.append(candidates[i])
                dfs(path, i+1)
                path.pop()
        dfs([], 0)
        return res