class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = set()
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]: continue
            target = nums[i] * (-1) #first triplet comes from nums[i]
            left = i + 1
            right = len(nums) - 1
            while left < right:
                value = nums[left] + nums[right]
                if value == target:
                    result.add(tuple(sorted([nums[i], nums[left], nums[right]])))
                    left += 1
                    right -= 1
                elif value < target:
                    left += 1
                else:
                    right -= 1

        return [list(t) for t in result]


