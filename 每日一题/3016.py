from collections import Counter,defaultdict

class Solution1:
    def minimumPushes(self, word: str) -> int:
        a = sorted(Counter(word).values(), reverse=True)
        return sum(c * (i // 8 + 1) for i, c in enumerate(a))
    
class Solution2:
    def minimumPushes(self, word: str) -> int:
        #统计每个字符个数然后排序来按
        d=defaultdict(int)
        for c in word:
            d[c]+=1
        d=dict(sorted(d.items(),key=lambda e:e[1],reverse=True))
        ans=0
        i=0
        #贪心算法 先放多的再放少的
        for k,v in d.items():
            ans+=v*(i//8+1)
            i+=1
        return ans