class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        adj_list = {i: [] for i in range(numCourses)}

        for course, prereq in prerequisites:
            adj_list[course].append(prereq)

        seen = set()

        def dfs(course):
            if course in seen:
                return False
            if len(adj_list[course]) == 0:
                return True
            
            seen.add(course)
            for prereq in adj_list[course]:
                if not dfs(prereq):
                    return False
            seen.remove(course)
            adj_list[course] = []
            return True


        for course in range(numCourses):
            if not dfs(course):
                return False

        return True
        

        