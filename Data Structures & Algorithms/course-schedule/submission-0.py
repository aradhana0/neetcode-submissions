class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        completion_state = [0] * numCourses
        adj = {}

        for u, v in prerequisites:
            if v not in adj:
                adj[v] = [u]
            else:
                adj[v].append(u)

        def canComplete(course):
            if completion_state[course] == 1:
                return False

            if completion_state[course] == 2:
                return True

            completion_state[course] = 1

            if course not in adj:
                completion_state[course] = 2
                return True

            for sub in adj[course]:
                if not canComplete(sub):
                    return False
            
            completion_state[course] = 2
            return True
 

        for course in range(numCourses):
            if not canComplete(course):
                return False

        return True