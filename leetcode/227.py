class Solution:
    def calculate(self, s: str) -> int:
        s=s.replace(' ','')
        stack=[]
        num=0
        pre_sign='+'
        for i in range(len(s)):
            char=s[i]
            if char.isdigit():
                num=num*10+int(char)
                
            if not char.isdigit() or i==len(s)-1:   # 遇到运算符
                if pre_sign=='+':
                    stack.append(num)
                elif pre_sign=='-':
                    stack.append(-num)
                elif pre_sign=='*':
                    top=stack.pop()
                    plus=top*num
                    stack.append(plus)
                elif pre_sign=='/':
                    top=stack.pop()
                    divde=int(top/num)
                    stack.append(divde)

                pre_sign=char
                num=0
        return sum(stack)
                
            
        
