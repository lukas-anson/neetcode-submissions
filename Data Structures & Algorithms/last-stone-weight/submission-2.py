class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        stones.sort()
        print(stones)

        while len(stones) > 1:
            heaviest = stones.pop()
            second_heaviest = stones.pop()

            stones.append(heaviest - second_heaviest)
            stones.sort()

        return stones[0]