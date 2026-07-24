from typing import List

"""
给定一个整数数组 nums ，返回该数组的所有可能的子集（幂集）。
解集 不能 包含重复的子集。你可以按 任意顺序 返回解集。
""" 
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        def bactrack(path, start_index):
            res.append(path.copy())

            if start_index >= len(nums):
                return
            
            for i in range(start_index, len(nums)):
                path.append(nums[i])
                bactrack(path, i+1)
                path.pop()  
        bactrack([], 0)
        return res