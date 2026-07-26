from collections import deque
from typing import List

"""
1091. 二进制矩阵中的最短路径
"""

class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        if grid[0][0]!=0 or grid[-1][-1]!=0:
            return -1

        rows = len(grid)
        columns = len(grid[0])
        queue = deque()
        direction = [(1,0),(-1,0),(0,1),(-0,-1),(1,1),(-1,1),(-1,-1),(1,-1)]
        time = 1

        queue.append((0,0))
        grid[0][0]=1

        while queue:
            size = len(queue)
            
            for _ in range(size):
                x,y = queue.popleft()
                # 到达终点
                if x==rows-1 and y==columns-1:
                    return time

                for dr,dc in direction:
                    next_x = x+dr
                    next_y = y+dc
                    if next_x<0 or next_x>=rows or next_y<0 or next_y>=columns:
                        continue
                    elif grid[next_x][next_y]!=0:
                        continue

                    grid[next_x][next_y]=1
                    queue.append((next_x,next_y))
            time+=1
        return -1
        

if __name__ == '__main__':
    s = Solution()
    print(s.shortestPathBinaryMatrix([[0,0,0,0,1],[1,0,0,0,0],[0,1,0,1,0],[0,0,0,1,1],[0,0,0,1,0]]))