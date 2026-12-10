class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if target not in nums: 
            return -1
        
        r = nums.index(target) - 1
        
        sorted_nums = sorted(nums)
        sorted_idx = sorted_nums.index(target)
        
        return (r + 1)
        #10, 13, 17, 0, 4, 7       target = 7, expected = 5
        #sorted = 0, 4, 7, 10, 13, 17    sorted_idx = 2
        #kaç defa rotate' lenmiş? r
        #return len(nums) - (r + 1)