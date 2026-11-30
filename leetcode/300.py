'''
300. 最长上升子序列
'''
'''
给定一个无序的整数数组，找到其中最长的上升 子序列 的长度。
'''
# 动态规划 # 回溯算法 #二分查找
from functools import cache

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n=len(nums)

        @cache
        def f(i): # j ~ i范围 最长上升子序列 
            if i==0:
                return 1
            
            max_length = 1
            for j in range(0,i):
                if nums[i]>nums[j]:
                    i_length = f(j)+1
                    max_length = max(max_length,i_length) 
            return max_length
        return max(f(i) for i in range(n))


# db数组
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n=len(nums)
        db=[1]*n
        for i in range(1,n):
            max_length = 1
            for j in range(0,i):
                if nums[i]>nums[j]:
                    i_length = max(db[i],db[j]+1)
                    max_length = max(max_length,i_length) 
            db[i] = max_length 
        return max(db)


if __name__ == '__main__':
    s=Solution()
    print(s.lengthOfLIS([10,9,2,5,3,7,101,18]))   
    print(s.lengthOfLIS([4,10,4,3,8,9]))   