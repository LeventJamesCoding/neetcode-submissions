public class Solution {
    public List<List<int>> ThreeSum(int[] nums) {
        Array.Sort(nums);
        List<List<int>> result = new List<List<int>>();
        for (int i=0; i < nums.Length-2; i++){
            if (i > 0 && nums[i] == nums[i-1]){
                continue;
            }
            int target = -nums[i];
            int left = i+1;
            int right = nums.Length - 1;
            while (left < right){
                int calc = nums[left] + nums[right]; 
                if(calc == target){
                    result.Add(new List<int>(){nums[i], nums[left], nums[right]});
                    left++;
                    right--;
                    while (left < right && nums[left] == nums[left-1])
                        left++;
                    while (left < right && nums[right] == nums[right+1])
                        right--;

                }else if (calc < target){
                    left++;
                }else{
                    right--;
                }
            }
        }
        return result;
    }
}
