"""
回文串
"""

class Solution:
    def isPalindrome(self, s: str) -> bool:
        #先整理字符串，只保留字母和数字
        s = s.lower()
        s = ''.join([c for c in s if c.isalnum()])

        left, right = 0, len(s) - 1
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True
            
    
if __name__ == "__main__":
    s = Solution()
    print(s.isPalindrome("A man, a plan, a canal: Panama"))
    print(s.isPalindrome("race a car"))
    print(s.isPalindrome(".,"))