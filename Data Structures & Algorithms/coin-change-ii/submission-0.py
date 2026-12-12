from functools import cache

class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        @cache
        def dfs(i, a):
            if a < 0 or i >= len(coins):
                return 0
            if a == 0:
                return 1
            
            # two options, use the coin or don't use the coin
            return dfs(i, a - coins[i]) + dfs(i + 1, a)

        return dfs(0, amount)
        
        

        