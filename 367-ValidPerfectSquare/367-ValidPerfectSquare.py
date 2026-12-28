# Last updated: 12/28/2026, 10:58:41 PM
class Solution(object):
    def isPerfectSquare(self, num):
        sqrt = int(num ** 0.5)
        return sqrt * sqrt == num