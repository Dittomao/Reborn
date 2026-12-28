# Last updated: 12/28/2026, 10:59:03 PM
class Solution:
    def romanToInt(self, s: str) -> int:
        roman={
            'I':1,
            'V':5,
            'X':10,
            'L':50,
            'C':100,
            'D':500,
            'M':1000
        }
        #simple yet mindblowing!!!
        total=0
        for i in range(len(s)-1):
            if roman[s[i]]<roman[s[i+1]]:
                total-=roman[s[i]]
            else:
                total+=roman[s[i]]
        return total+roman[s[-1]]
        #I added the last character before checking for a smaller one since its anyway gonna be additive.
        #the loop only reaches till the second last character and hence I added up the last one.