class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if not prerequisites:
            return True
        adjList = defaultdict(list)

        for src,dst in prerequisites:
            if src not in adjList:
                adjList[src] = []
            if dst not in adjList:
                adjList[dst] = []
            adjList[dst].append(src)

        print(adjList)
        visit = set()
        path = set()
        def dfs(course):
            if course in visit:
                return False

            if adjList[course] == []:
                return True

            visit.add(course)
            for i in adjList[course]:
                if not dfs(i):
                    return False
            visit.remove(course)
            adjList[course]  = []
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True


        