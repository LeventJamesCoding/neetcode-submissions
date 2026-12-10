class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for number in numbers:
            diff = target - number
            if self.find_bs(numbers, diff):
                return [numbers.index(number) + 1, numbers.index(diff) + 1]

    def find_bs(self, arr: list[int], value: int) -> bool:
        if not arr:
            raise ValueError("Array is empty") 

        left = 0
        right = len(arr) - 1

        while left <= right:
            mid = (left + right) // 2
            
            if arr[mid] == value:
                return True

            if value < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1

        return False