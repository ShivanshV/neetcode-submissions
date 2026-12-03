class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courses = defaultdict(list)

        for c in prerequisites:
            course = c[0]
            prereq = c[1]
            courses[course].append(prereq)
            if prereq not in courses:
                courses[prereq] = []
        
        visited = set()
        def dfs(course):
            if course in visited:
                return False
            
            if len(courses[course]) == 0:
                
                return True
            
            visited.add(course)

            for pre in courses[course]:
                res = dfs(pre)
                if res == False:
                    return False
                else:
                    courses[course] = []
            
            visited.remove(course)

            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return False
        
        return True


            
        
   
