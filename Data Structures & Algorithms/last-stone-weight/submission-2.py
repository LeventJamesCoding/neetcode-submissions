class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) == 1: 
            return stones[0]

        while len(stones) >= 2:
            stones.sort() 
            
            stone_one = stones.pop() 
            stone_two = stones.pop() 
            
            if stone_one != stone_two:
                diff = stone_one - stone_two
                stones.append(diff)
        return stones[0] if stones else 0