class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        answer = nums[0]
        curr_min = 1
        curr_max = 1

        for num in nums:
            temp = curr_max * num
            curr_max = max(curr_max * num, curr_min * num, num)
            curr_min = min(temp, curr_min * num, num)
            answer = max(answer, curr_max)

        return answer

        