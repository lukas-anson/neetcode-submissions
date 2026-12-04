class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:


        # go through each element in nums
        # if len(q) == 0: 
        #   add element's index into q
        # while q[-1] < element
        #   q.pop()
        # q.append(element's index)
        # 
        
        output = []
        q = deque()
        l = r = 0

        while r < len(nums):

            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            if q[0] < l:
                q.popleft()
            
            # only start adding to output when r >= k

            if r+1 >= k:
                output.append(nums[q[0]])
                l+=1
            
            r+=1
        return output





        

            

