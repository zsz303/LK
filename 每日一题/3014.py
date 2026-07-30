"""
3014. 最小按键次数
1:   2:afg  3:bhi  4:cjk  5:dlm  6:eno  7:pqrs  8:tuv  9:wxyz  
输入:word = "abcde"
输出:5
解释：图片中给出的重新映射方案的输入成本最小。
"a" -> 在按键 2 上按一次
"b" -> 在按键 3 上按一次
"c" -> 在按键 4 上按一次
"d" -> 在按键 5 上按一次
"e" -> 在按键 6 上按一次
总成本为 1 + 1 + 1 + 1 + 1 = 5 。
可以证明不存在其他成本更低的映射方案。
自定义映射方案：证明不存在其他成本更低的映射方案。
"""

class Solution:
    def minimumPushes(self, word: str) -> int:
        cnt = 0
        n = len(word)
        x = 1
        while n:
            if n >= 8:
                cnt += 8 * x 
                n -= 8
            else:
                cnt += n * x 
                n = 0
            x += 1
        return cnt
