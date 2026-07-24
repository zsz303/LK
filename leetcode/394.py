class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        current_num=0

        for char in s:
            if char.isdigit():
                current_num=current_num*10+int(char)


            elif char=='[':
                stack.append(current_num)
                current_num=0
                stack.append('[')

            elif char==']':
                sub_strs=[]
                while stack[-1]!='[':
                    sub_strs.append(stack.pop())

                sub_strs.reverse()
                inner_str=''.join(sub_strs)

                stack.pop()

                repeat_time = stack.pop()

                stack.append(inner_str*repeat_time)

            else:
                stack.append(char)
        return ''.join(stack)