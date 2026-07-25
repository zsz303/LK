from typing import List

"""
给定一个字符串 s，将 s 分割成一些回文串，使每个子串都是回文串。
返回 s 所有可能的分割方案。
"""

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []

        def is_palindrome(s: str) -> bool:
            return s == s[::-1]

        def dfs(path, start_index):
            if start_index >= len(s):
                res.append(path.copy())
                return
            
            for i in range(start_index, len(s)):
                if is_palindrome(s[start_index:i+1]):
                    path.append(s[start_index:i+1])
                    dfs(path, i+1)
                    path.pop()
            
        dfs([], 0)
        return res
