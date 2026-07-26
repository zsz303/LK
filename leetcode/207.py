from typing import List
from collections import deque

"""
207. 课程表
有向图判断是否有环，有环则不能完成课程，否则可以完成课程
"""

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # 构建入度表
        in_degree = [0]*numCourses
        # 构建邻接表
        adj_list = [[] for _ in range(numCourses)]
        for course,pre in prerequisites:
            in_degree[course]+=1   
            adj_list[pre].append(course)                
        queue = deque()

        for i in range(numCourses):
            if in_degree[i]==0:
                queue.append(i)

        while queue:
            course = queue.popleft()
            for next_course in adj_list[course]:
                in_degree[next_course]-=1
                if in_degree[next_course]==0:
                    queue.append(next_course)
        
        for i in range(numCourses):
            if in_degree[i]!=0:
                return False
            
        return True
            


        
