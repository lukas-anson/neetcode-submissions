class Solution:
    def canJump(self, nums: List[int]) -> bool:

        # [1,2,1,0,1]

        goal = 1
        index = len(nums) - 2

        while index >= 0:
            if nums[index] >= goal:
                goal = 1
            else:
                goal += 1
                
            index -= 1


        return goal == 1

            


