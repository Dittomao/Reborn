# Last updated: 12/28/2026, 10:58:44 PM
class Solution(object):
    def addDigits(self, num):
        if num == 0:
            return 0
        if num % 9 == 0:
            return 9
        else:
            return num % 9
        