from typing import List


class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        mat=[[0]*n for _ in range(n)]
        cout=1
        stat_indx=0

        # 修复：循环条件改为 cout <= n*n
        while cout <= n*n:
            # 从左到右
            for j in range(stat_indx, n-stat_indx):
                mat[stat_indx][j]=cout
                cout+=1
            # 从上到下（跳过第一行，因为已填充）
            for i in range(stat_indx+1, n-stat_indx):
                mat[i][n-1-stat_indx]=cout
                cout+=1
            # 从右到左（跳过第一列和最后一列）
            if stat_indx < n-1-stat_indx:  # 避免单行时重复
                for j in range(n-2-stat_indx, stat_indx-1, -1):
                    mat[n-1-stat_indx][j]=cout
                    cout+=1
            # 从下到上（跳过第一行和最后一行）
            if stat_indx < n-1-stat_indx:  # 避免单列时重复
                for i in range(n-2-stat_indx, stat_indx, -1):
                    mat[i][stat_indx]=cout
                    cout+=1
            
            stat_indx += 1  # 修复：放在四个方向循环之后

        return mat
if __name__ == '__main__':

    s=Solution()
    print(s.generateMatrix(4))
