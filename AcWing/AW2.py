'''
01背包问题
'''
'''
递归深度1000，递归深度不能超过1000
使用sys.setrecursionlimit(10000)设置递归深度为10000
'''
import sys
sys.setrecursionlimit(10000)

# 动态规划 # 贪心算法
# ACM模式

from functools import cache

parts=input().split() # 物品数量和背包容量
n=int(parts[0]) # 物品数量
V=int(parts[1]) # 背包容量
volume=[]
worth=[]
for _ in range(n):
    parts=input().split() # 物品重量和价值
    volume.append(int(parts[0])) # 物品重量
    worth.append(int(parts[1])) # 物品价值

@cache
def f(i,V): # 从0到i，选择物品，当前背包容量为rest_V，使使价值最大    
    if i==0:
        return 0
    # 背包容量为0时，应该可选
    # if V==0:
    #     return 0

    # 选择物品i
    if V>=volume[i-1]:
        a=worth[i-1]+f(i-1,V-volume[i-1])
        # 不选择物品i
        b=f(i-1,V)
        return max(a,b) 
    else:
        return f(i-1,V)


# ========================================

#db数组
parts=input().split() # 物品数量和背包容量
n=int(parts[0]) # 物品数量
V=int(parts[1]) # 背包容量
volume=[]
worth=[]
for _ in range(n):
    parts=input().split() # 物品重量和价值
    volume.append(int(parts[0])) # 物品重量
    worth.append(int(parts[1])) # 物品价值

db=[[0 for _ in range(V+1)] for _ in range(n+1)]    
# base case
for i in range(n+1):
    for v in range(V+1):
        if v>=volume[i-1]:
            a=worth[i-1]+db[i-1][v-volume[i-1]]
            # 不选择物品i
            b=db[i-1][v]
            db[i][v]= max(a,b) 
        else:
            db[i][v]=db[i-1][v]
        


print(db[n][V])    
print(f(n,V))