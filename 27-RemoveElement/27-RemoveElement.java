// Last updated: 12/28/2026, 10:58:54 PM
class Solution {
    public int removeElement(int[] nums, int val) {
        int k = 0; 
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] != val) {
                nums[k] = nums[i]; 
                k++; 
            }
        }    
        return k; 
    }
}