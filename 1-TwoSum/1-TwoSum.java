// Last updated: 12/28/2026, 10:59:13 PM
import java.util.HashMap;
import java.util.Map;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        // Create a Map to store (Value, Index)
        Map<Integer, Integer> map = new HashMap<>();
        
        for (int i = 0; i < nums.length; i++) {
            int complement = target - nums[i];
            
            // Check if the complement is already in the map
            if (map.containsKey(complement)) {
                return new int[] { map.get(complement), i };
            }
            
            // If not found, put the current number and index in the map
            map.put(nums[i], i);
        }
        
        // Return empty array if no solution is found (though the problem says one exists)
        return new int[] {};
    }
}