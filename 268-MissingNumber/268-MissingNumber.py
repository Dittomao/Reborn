# Last updated: 12/28/2026, 10:58:42 PM
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n=len(nums)
        return n*(n+1)//2-sum(nums)
        