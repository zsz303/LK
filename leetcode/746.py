'''
最小成本爬楼梯
'''
'''
'''
from functools import cache

class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        @cache
        def f(i):
            if  i==0:
                return 0
            if  i==1:
                return 0
            one = f(i-1)+cost[i-1]
            two = f(i-2)+cost[i-2]
            return min(one,two)
        #return f(len(cost))
        
        n=len(cost)
        f = [0]*(n+1)
        for i in range(2, n+1):
            f[i] = min(f[i-1]+cost[i-1], f[i-2]+cost[i-2])
        return f[n]

        def f2(i):
            n=len(cost)
            f = [0]*(n+1)
            for i in range(2, n+1):
                f[i] = min(f[i-1]+cost[i-1], f[i-2]+cost[i-2])
            return f[n]
    

            
    
if __name__ == '__main__':
    s=Solution()
    print(s.minCostClimbingStairs([10,15,20]))