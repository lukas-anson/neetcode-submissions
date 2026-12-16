class Solution:
    def minimumTime(self, n: int, relations: List[List[int]], time: List[int]) -> int:

        adj_list = {i:[] for i in range(1, n + 1)}
        for prereq, course in relations:
            adj_list[course].append(prereq)

        completed = {}

        def dfs(course):
            if course in completed:
                return completed[course]
            

            latest_prereq = 0
            for prereq in adj_list[course]:
                latest_prereq = max(latest_prereq, dfs(prereq))
            completed[course] = latest_prereq + time[course - 1]
            return completed[course]

        longest = 0
        for course in range(1, n + 1):
            longest = max(longest, dfs(course))
        return longest

        # completed = set()
        # time: [2,5,3,4]

        # 1: 2
        # 2: 5
        # 3: 3
        # 4: 4

        # 1: []
        # 2: []
        # 3: [1,2]
        # 4: [3]

        # completed(1,2)
        # time = 8
        
        # go through time list and compare to relations list and if relations list is empty for time then max(time, that index' time) move to next
        # if prereq already complete then we do nothing and if the index we were on had prereq, we add that index's time onto the time variable