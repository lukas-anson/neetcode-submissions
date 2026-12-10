class Solution:
    def climbStairs(self, n: int) -> int:

        cache = {}

        def dfs(step):
            if step <= 1:
                return 1
            if step in cache:
                return cache[step]
            cache[step] = dfs(step - 1) + dfs(step - 2)
            return cache[step]

        return dfs(n)


        