'''
198. 打家劫舍 动态规划
'''
'''
1.多cai树 选或不选 -回溯算法
2.动态规划

'''

from functools import cache
class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        max_money=-float('inf')

        def backtracking(i,cur_money):
            nonlocal max_money
            if i>=n:
                max_money=max(max_money,cur_money)
                return
            # 选
            cur_money+=nums[i]
            backtracking(i+2,cur_money)
            # 回溯
            cur_money-=nums[i]
            # 不选
            backtracking(i+1,cur_money)
        backtracking(0,0)
        return max_money
    


    '''
    直接    定义运算公式
    f(i)=max(nums[i]+f(i+2),f(i+1))
    '''
    def rob2(self, nums: list[int]) -> int:
        n=len(nums)

        # 返回从i开始到结束的最大金额
        @cache
        def f(i):
            if i>=n:
                return 0
            # 选
            steal=nums[i]+f(i+2)
            # 不选
            skip=f(i+1)
            return max(steal,skip)
        
        return f(0)
    
    def rob3(self, nums: list[int]) -> int:
        n=len(nums)
        dp=[0]*(n+2)
        for i in range(n-1,-1,-1):
            dp[i]=max(dp[i+2]+nums[i],dp[i+1])
        return dp[0]

if __name__ == '__main__':
    nums=[2,7,9,3,1,9,9,9]
    print(Solution().rob3(nums))