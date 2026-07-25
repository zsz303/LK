from typing import List

"""
给定一个二维网格 board 和一个单词 word，找出单词是否存在于网格中。
单词中的字母顺序，通过相邻的单元格内的字母构成，
“相邻”单元格是水平相邻或垂直相邻的单元格。
同一个单元格字母单元不能重复使用。
"""

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        res = []
        rows = len(board)
        columns = len(board[0])

        def dfs(row,column,i):
            if i == len(word)-1:
                return True

            if row < 0 or row >= rows or column < 0 or column >= columns:
                return False
            if board[row][column] == '#':
                return False
            if board[row][column] != word[i]:
                return False
            
            temp = board[row][column]
            board[row][column] = '#'
            res = dfs(row+1,column,i+1) or dfs(row-1,column,i+1) or dfs(row,column+1,i+1) or dfs(row,column-1,i+1)
            board[row][column] = temp

            return res
        for i in range(rows):
            for j in range(columns):
                if board[i][j] == word[0] and dfs(i,j,0):
                        return True
        return False