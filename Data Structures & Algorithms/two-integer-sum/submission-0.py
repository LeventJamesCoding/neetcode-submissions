class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dct = dict()

        for i in range(len(nums)):
            diff = target - nums[i]
            if nums[i] in dct:
                return [dct[nums[i]], i]

            dct[diff] = i

        return []