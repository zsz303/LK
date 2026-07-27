from collections import deque
"""
快乐数
"""

class Solution:
    def isHappy(self, n: int) -> bool:
        gc =[]
        # 计算每个数字的平方和

        def sshu(s):
            if s == 1:
                return True
            if s in gc:
                return False
            gc.append(s)
            S=[]
            while s:
                S.append(s%10)
                s //= 10
            x = 0
            for i in S:
                x += i**2
            return sshu(x)
        
        return sshu(n)
        
        

            