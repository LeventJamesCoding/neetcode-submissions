class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dictionary = {}
        for num in nums:
            dictionary[num] = 1 + dictionary.get(num, 0)

        sorted_dict = dict(sorted(dictionary.items(), key=lambda x: x[1], reverse=True))
        result = list(sorted_dict.keys())[:k]
        
        return result