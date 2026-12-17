import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        INF = 2**31-1
        visited = [INF]*(n+1)
       
        heap = []
        heapq.heappush(heap, (0, k))
       
        while heap:
            time, node = heapq.heappop(heap)
            if visited[node] == INF:
                visited[node] = time
                for edge in times:
                    if edge[0] == node:
                        heapq.heappush(
                            heap,
                            (time+edge[2], edge[1])
                            )
        max_time = max(visited[1:])
        if max_time == INF:
            return -1
        return max_time
