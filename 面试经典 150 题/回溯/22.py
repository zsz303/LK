"""
生成括号
LeetCode 22. 括号生成
"""

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []

        def dfs(path: list[str], left: int, right: int):
            if left == n and right == n:
                res.append(''.join(path))
                return

            if left < n:
                path.append('(')
                dfs(path, left + 1, right)
                path.pop()

            if right < left:
                path.append(')')
                dfs(path, left, right + 1)
                path.pop()

        dfs([], 0, 0)
        return res