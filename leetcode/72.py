'''
编辑距离
'''
'''
给你两个单词 word1 和 word2， 请返回将 word1 转换成 word2 所使用的最少操作数  。
你可以对一个单词进行如下三种操作：
插入一个字符
删除一个字符
替换一个字符
'''
from functools import cache

# 动态规划
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        
        @cache       # 我们默认(i-1,j-1)前已经是优化后的结果
        def f(i, j): # 从word1[0:i]和word2[0:j]fw，编辑距离
            
            # base case 
            if i == -1:  # word1为空  
                return j+1
            if j == -1:  # word2为空  
                return i+1

            if word1[i] == word2[j]:  # 最后一个字符相等
                return f(i-1, j-1)           
            else:  # 最后一个字符不相等
                return min(f(i-1, j), f(i, j-1), f(i-1, j-1)) + 1  # 取三个子问题中的较小值 (可连续)
                    #  删除word1[i]  插入word2[j]  替换word1[i]为word2[j]
        
        return f(m-1, n-1)

if __name__ == '__main__':
    s = Solution()
    print(s.minDistance("horse", "ros"))  