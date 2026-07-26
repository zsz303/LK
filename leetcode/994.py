from collections import deque
from typing import List

"""
994. 腐烂的橘子
"""

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        rows = len(grid)
        columns = len(grid[0])
        direction = [(1,0),(-1,0),(0,1),(-0,-1)]
        time = 0

        fresh_oranges = 0
        for i in range(rows):
            for j in range(columns):
                cur_num = grid[i][j]
                if cur_num==2:
                    queue.append((i,j))
                elif cur_num==1:
                    fresh_oranges+=1

        if fresh_oranges==0 and len(queue)==0:
            return 0
        
        while queue:
            size = len(queue)
            if size==0:
                break
            for _ in range(size):
                row,column = queue.popleft()
                
                for dr,dc in direction:
                    next_row = row+dr
                    next_column = column+dc

                    if next_row<0 or next_row>=rows or next_column<0 or next_column>=columns:
                        continue
                    elif grid[next_row][next_column]!=1:
                        continue
                    
                    grid[next_row][next_column]=2
                    fresh_oranges-=1
                    queue.append((next_row,next_column))
            time+=1
        if fresh_oranges>0:
            return -1
        return time-1
        
if __name__ == '__main__':
    s = Solution()
    print(s.orangesRotting([[1,2]]))
