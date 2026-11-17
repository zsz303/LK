'''
41. 缺失的第一个正数
'''

from typing import List


class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:

        # 暴力法
        # i=1
        # while True:
        #     if i not in nums:
        #         return i
        #     i+=1

        #hash表
        # nums_sets=set(nums)
        # i=1
        # while True:
        #     if i in nums_sets:
        #         i+=1
        #     else:
        #         return i

        # 原地哈希
        i=0
        while i<len(nums):
            num=nums[i]
            if i==num-1:
                i+=1
            else:
                if 1<=num<=len(nums) and nums[nums[i]-1]!=nums[i]:
                    nums[i],nums[num-1]=nums[num-1],nums[i]
                else:
                    i=i+1
        for i in range(len(nums)):
            if i==nums[i]-1:
                pass
            else:
                return i+1
            
        return len(nums)+1
            
if __name__ == '__main__':
    s=Solution()
    print(s.firstMissingPositive([100000, 3, 4000, 2, 15, 1, 99999]))
