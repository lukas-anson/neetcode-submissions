from collections import deque
class Solution:
    def minimumTime(self, n: int, relations: List[List[int]], time: List[int]) -> int:

        graph = {course: [] for course in range(1, n + 1)}
        indegree = [0] * (n + 1)

        for prereq, course in relations:
            graph[prereq].append(course)
            indegree[course] += 1
        
        finish = [0] * (n + 1)
        q = deque()
        for course in range(1, n + 1):
            if indegree[course] == 0:
                finish[course] = time[course - 1]
                q.append(course)
        
        while q:
            curr_course = q.popleft()

            for next_course in graph[curr_course]:
                finish[next_course] = max(finish[next_course], finish[curr_course] + time[next_course - 1])
                indegree[next_course] -= 1
                if indegree[next_course] == 0:
                    q.append(next_course)
        
        longest = 0
        for course in range(1, n + 1):
            longest = max(longest, finish[course])
        return longest
