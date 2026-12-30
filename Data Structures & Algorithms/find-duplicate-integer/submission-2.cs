public class Solution {
    public int FindDuplicate(int[] nums) {
        HashSet<int> seen = new HashSet<int>();
        foreach(int element in nums){
            if (seen.Contains(element)){
                return element;
            }
            seen.Add(element);
        }
        return -1;
    }
}
