public class Solution {
    public int FindDuplicate(int[] nums) {
        HashSet<int> set = new HashSet<int>();
        foreach(int element in nums){
            if (set.Contains(element)){
                return element;
            }
            set.Add(element);
        }
        return -1;
    }
}
