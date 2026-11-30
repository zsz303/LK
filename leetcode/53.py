'''
53. 最大子数组和
'''
'''
给你一个整数数组 nums ，请你找出一个具有最大和的连续子数组（子数组最少包含一个元素），返回其最大和。
子数组是数组中的一个连续部分。
'''
from functools import cache


#动态规划 #前缀和
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n=len(nums)

        # def f(i): #0-i范围 最大子序和 (范围形式定义)
        #     if i==0:
        #         return nums[i]
        #不是万能的 除非加条件

        @cache
        def f(i): #0-i范围 *以i结尾的* 最大子序和  (结尾形式定义)
            if i==0:
                return nums[i]
            f_i_1 = f(i-1)
            if f_i_1>0: # 有贡献
                return f_i_1+nums[i]
            else: # 没有贡献
                return nums[i]
        return max([f(i) for i in range(n)])

if __name__ == '__main__':
    s=Solution()
    print(s.maxSubArray([-2,1,-3,4,-1,2,1,-5,4]))   