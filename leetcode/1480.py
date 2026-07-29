class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]
        return nums

if __name__ == '__main__':
    s = Solution()
    print(s.runningSum([1, 2, 3, 4]))
    print(s.runningSum([1, 1, 1, 1, 1]))
    print(s.runningSum([3, 1, 2, 10, 1]))