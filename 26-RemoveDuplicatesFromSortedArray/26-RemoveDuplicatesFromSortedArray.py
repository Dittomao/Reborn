# Last updated: 12/28/2026, 10:58:56 PM
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0
        #'k' is the write pointer for unique elements
        k = 1 
        
        #'i' is the read pointer that scans the array
        for i in range(1, len(nums)):
            #if current element is different from the previous unique one
            if nums[i] != nums[i - 1]:
                #move it to the 'k' position and increment k
                nums[k] = nums[i]
                k += 1
        return k
        #the above is an example of a two pointer approach. I did do this on my own but leetcodes's way of evaluating is different such that it demanded no list to be created which means the space complexity should be O(1).