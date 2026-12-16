class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        connections = defaultdict(list)
        for node in times:
            source, target, time = node
            connections[source].append((target,time))


        
        heap = [(0,k)]
        visited = set()

        
        minTime = 0

        while heap:
            time, node  = heapq.heappop(heap)
            if node in visited:
                continue;
            
            visited.add(node)
            minTime = time

            for newNode, newTime in connections[node]:
                if newNode not in visited:
                    heapq.heappush(heap, (time+newTime, newNode))
        
        return minTime if len(visited) == n else -1


            






