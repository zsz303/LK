"""
最小回文排列 I
给定字符串 s，重新排列字符，构造字典序最小的回文串
"""

class Solution:
    def smallestPalindrome(self, s: str) -> str:
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1

        half = []
        mid = ''

        for i in range(26):
            if cnt[i] == 0:
                continue
            half.append(chr(i + 97) * (cnt[i] // 2))
            if mid == '' and cnt[i] % 2 == 1:
                mid = chr(i + 97)

        left = ''.join(half)
        return left + mid + left[::-1]