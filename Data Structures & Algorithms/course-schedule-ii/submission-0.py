class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:


        # create an adj_list for all the courses and prereq
        # go through numCourses and do dfs to see if you can take it
        # store the course that you are on into seen set so check for any circular dep.
        # if you can take it, then clear out the adj_list[course] for the on that you saw was possible so other calls don't have to dfs and know it's solved
        # also clear out the seen list as you're done going through that course
        # we need to some how store the order. 
        # maybe we have a global answer list and when we hit an empty list in the adj_list we append that value to the global list as we bubble back up  
        
        adj_list = {i: [] for i in range(numCourses)}
        for course, prereq in prerequisites:
            adj_list[course].append(prereq)

        answer_list = []
        seen = set()
        done = set()
        
        def dfs(course):
            if course in done:
                return True

            if course in seen:
                return False
            
            seen.add(course)
            for prereq in adj_list[course]:
                if not dfs(prereq):
                    return False
            done.add(course)
            seen.remove(course)
            answer_list.append(course)
            return True


        for course in range(numCourses):
            if not dfs(course):
                return []
        
        return answer_list
        
        