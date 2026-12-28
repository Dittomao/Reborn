# Last updated: 12/28/2026, 10:59:00 PM
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        longest_pre = []
 
        if strs and len(strs) > 0: #this one is identifiable by a test case after a basic solution.
            strs = sorted(strs) 
            first, last = strs[0], strs[-1] 
            for i in range(len(first)):
                if len(last) > i and last[i] == first[i]:
                    longest_pre.append(last[i])
                else:
                    return "".join(longest_pre)
        return "".join(longest_pre)
        #yo this shit was the one that was actually easy unlike the others till now.
        #If you sort the strings alphabetically, you only ever need to compare the first word and the   last word in the sorted list. Anything they share in common must be shared by everything in between!