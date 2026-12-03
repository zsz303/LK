'''
91. 解码方法
'''
'''
'''
from functools import cache
class Solution:
    def numDecodings(self, s: str) -> int:
        VALID ={str(i) for i in range(10,27)}

        @cache # 记忆化搜索
        def f(i): # 0-i个数的方法个数
            if i==-1:
                return 1
            if i==0:
                if s[0]!='0':
                    return 1
                else:
                    return 0
                
            if s[i]!='0':
                one = f(i-1)
            else:
                one = 0

            if s[i-1:i+1] in VALID:
                two=f(i-2)
            else:
                two=0

            return one+two
        
        
        return f(len(s)-1)
