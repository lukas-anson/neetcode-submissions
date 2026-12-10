class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]

        def best_rob(nums):
            cache = [-1] * len(nums)
    
            def dfs(i):
                
                if i < 0:
                    return 0
    
                if cache[i] != -1:
                    return cache[i]
    
                cache[i] = max(dfs(i-1), nums[i] + dfs(i-2))
                return cache[i]

            return dfs(len(nums) - 1)
            
        return max(best_rob(nums[1:]), best_rob(nums[:-1]))
    


