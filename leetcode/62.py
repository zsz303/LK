'''
62. 不同路径
'''
'''
一个机器人位于一个 m x n 网格的左上角 （起始点在下图中标记为“Start” ）。
机器人每次只能向下或向右移动一步。机器人试图达到网格的右下角（在下图中标记为“Finish”）。
有多少条不同的路径？
'''
# 动态规划 # 回溯算法 

from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        @cache  # 缓存装饰器，避免重复计算 dfs 的结果（一行代码实现记忆化）
        def dfs(i: int, j: int) -> int:
            if i < 0 or j < 0:
                return 0
            if i == 0 and j == 0:
                return 1
            return dfs(i - 1, j) + dfs(i, j - 1)
        return dfs(m - 1, n - 1)



class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        db = [[0] * (n+1) for _ in range(m+1)]
        db[0][0] = 1
        for i in range(0, m):
            for j in range(0, n):
                if i==0 and j==0:
                    continue
                else:
                    db[i][j] = db[i - 1][j] + db[i][j - 1]
        return db[m-1][n-1]
    
    def uniquePaths_1(self, m: int, n: int) -> int:
        db = [[1] * n for _ in range(m)]
        for i in range(1, m):
            for j in range(1, n):
                db[i][j] = db[i - 1][j] + db[i][j - 1]
        return db[-1][-1]