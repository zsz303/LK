'''
20. 有效的括号
'''
'''
给一个字符串 s，判断字符串是否有效。
字符串需满足：
左括号必须用相同类型的右括号闭合。
左括号必须以正确的顺序闭合。
'''
'''
有效字符串为空字符串。
'''

class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for i in s:
            if i in ['(','{','[']:
                stack.append(i)
            else:
                if not stack:
                    return False
                if stack[-1] == '(' and i != ')':
                    return False
                if stack[-1] == '{' and i != '}':
                    return False
                if stack[-1] == '[' and i != ']':
                    return False
                stack.pop()
        return len(stack) == 0
