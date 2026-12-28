# Last updated: 12/28/2026, 10:58:37 PM
class Solution:
    def findNthDigit(self, n: int) -> int:

        digit = 1
        start = 1
        count = 9

        while n > digit * count:
            n -= digit * count
            digit += 1
            start *= 10
            count *= 10

        number = start + (n - 1) // digit

        return int(str(number)[(n-1) % digit])

        
        