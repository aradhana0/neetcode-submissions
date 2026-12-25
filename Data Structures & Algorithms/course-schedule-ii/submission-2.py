class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        course_order = []
        completion_state = [0] * numCourses
        adj = [[] for _ in range(numCourses)]

        for course, pre in prerequisites:
            adj[pre].append(course)
            

        def canComplete(course):
            if completion_state[course] == 1:
                return False

            if completion_state[course] == 2:
                return True

            # if len(adj[course]) == 0:
            #     course_order.append(course)
            #     completion_state[course] = 2
            #     return True

            completion_state[course] = 1

            for nextCourse in adj[course]:
                if not canComplete(nextCourse):
                    return False

            completion_state[course] = 2
            course_order.append(course)
            return True

        for course in range(numCourses):
            if not canComplete(course):
                return []

        return course_order[::-1]