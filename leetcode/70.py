'''
70. 爬楼梯 动态规划 +哈希表
记忆化搜索
'''
'''
假设你正在爬楼梯。需要 n 阶你才能到达楼顶。
每次你可以爬 1 或 2 个台阶。你有多少种不同的方法可以爬到楼顶呢？
'''
class Solution:
    def climbStairs(self, n: int) -> int:
        memory = {}
        def f(x):
            if x == 0:
                return 1
            if x == 1:
                return 1
            if x in memory:
                return memory[x]
        
            ways_number = f(x-1) + f(x-2)
            memory[x] = ways_number
            return ways_number
        return f(n)

if __name__ == '__main__':
    s = Solution()
    print(s.climbStairs(3))
    print(s.climbStairs(44))


'''
记忆库
@cache
装饰器，用于缓存函数的返回值，避免重复计算。
当函数的参数相同，直接返回缓存的返回值，而不是重新计算。
'''
from functools import cache

class Solution2:
    def climbStairs(self, n: int) -> int:
        
        @cache
        def f(x):
            if x == 0:
                return 1
            if x == 1:
                return 1
            return f(x-1) + f(x-2)
        return f(n)
    
S = Solution2()
print(S.climbStairs(3))
print(S.climbStairs(55))


'''
动态规划 +哈希表 
dp[i] 表示爬到第i阶的方法数
'''
def climbStairs3(n: int) -> int:
    if n == 0:
        return 1
    if n == 1:
        return 1
    dp = [0] * (n+1)
    dp[0] = 1
    dp[1] = 1
    for i in range(2, n+1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]


x = climbStairs3(44)
print(x)