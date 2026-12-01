'''
最长公共子序列
'''
'''
输入：
text1 = "abcde"
text2 = "ace"

输出：3  
解释：最长公共子序列是 "ace" ，它的长度为 3 。
'''
from functools import cache

# 动态规划
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)

        @cache
        def f(i, j): # 从text1[0:i]和text2[0:j]fw，最长公共子序列的长度
                
                # base case 
            if i < 0 or j < 0:  # text1为空  
                return 0
            
            if text1[i] == text2[j]:  # 最后一个字符相等
                return f(i-1, j-1) + 1                
            else:  # 最后一个字符不相等
                return max(f(i-1, j), f(i, j-1))  # 取两个子问题中的较大值 (可连续)
        
    

        def f_2(i, j):
            db=[[0]*(n+1) for _ in range(m+1)]

            for i in range(1,m+1):
                for j in range(1,n+1):
                    if text1[i-1]==text2[j-1]:
                        
                        db[i][j]=db[i-1][j-1]+1
                    else:
                        db[i][j]=max(db[i-1][j],db[i][j-1]) 
            return db[m][n]

        # 1
        return f(m-1, n-1)
        # 2
        return f_2(m-1, n-1)

if __name__ == '__main__':
    s = Solution()
    print(s.longestCommonSubsequence("abcde", "ace"))  
