'''
46. 全排列
'''
'''
给定一个不含重复数字的数组 nums ，返回其 所有可能的*全排列*。
你可以 按任意顺序 返回答案
'''
from typing import List
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        path =[]
        def bactrack(path, start_index):
            if len(path) == len(nums):
                res.append(path.copy())
                return
            
            for i in range(len(nums)):
                if nums[i] in path:
                    continue
                path.append(nums[i])
                bactrack(path, i+1)
                path.pop()

        bactrack([], 0)
        return res