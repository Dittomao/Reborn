# Last updated: 12/28/2026, 10:59:14 PM
class Solution:
    def isPalindrome(self, x: int) -> bool:
        word = str(x)
        drow=word[::-1]
        if word==drow:
            return True
        else:
            return False




        

        