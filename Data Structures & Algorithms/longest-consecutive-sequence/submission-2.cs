public class Solution {
    public int LongestConsecutive(int[] nums) {
        if (nums.Length == 0) return 0;

        Array.Sort(nums);

        int max = 0;
        int counter = 1;

        for (int i = 1; i < nums.Length; i++) {
            if (nums[i - 1] == nums[i]) {
                continue;
            } else if (nums[i - 1] + 1 == nums[i]) {
                counter++;
            } else {
                max = Math.Max(max, counter);
                counter = 1;
            }
        }

        max = Math.Max(max, counter);
        return max;
    }
}