from typing import List

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        def get_start_num(nums):
            return nums[0]
        intervals.sort(key=get_start_num)

        res=[]
        i=0
        cur = intervals[i]
        while i+1<len(intervals):
            next = intervals[i+1]
            if cur[1]>=next[0]:
                cur[1]=max(next[1],cur[1])
            else:
                res.append(cur)
                cur=next
            i+=1
        res.append(cur)
        return res
    

if __name__ == '__main__':
    s=Solution()
    print(s.merge([[1,3],[2,6],[8,10],[15,18]]))