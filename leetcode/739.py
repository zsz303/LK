from typing import List

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        n=len(temperatures)
        answer=[0]*n

        for i in range(n):
            cur_temperature=temperatures[i]
            while stack!=[]:
                if cur_temperature>temperatures[stack[-1]]:
                    pre_index=stack.pop()
                    answer[pre_index]=i-pre_index
                else:
                    break
            stack.append(i)
        return answer


