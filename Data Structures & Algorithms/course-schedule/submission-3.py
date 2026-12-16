class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereqs = defaultdict(list)
        for courses in prerequisites:
            core = courses[0]
            pre = courses[1]

            prereqs[core].append(pre)
            if pre not in prereqs:
                prereqs[pre] = []
        
        visited = set()
        def dfs(course):
            if not prereqs[course]:
                return True
            
            if course in visited:
                return False
            
            visited.add(course)
            
            for courseElem in prereqs[course]:
                valid = dfs(courseElem)
                if valid == False:
                    return False
            
            prereqs[course] = []
            return True
        
        for course in prereqs.keys():
            if dfs(course) == False:
                return False

        return True



       