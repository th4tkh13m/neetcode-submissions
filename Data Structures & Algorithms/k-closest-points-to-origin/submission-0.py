class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        import heapq
        heap = []

        heapq.heapify(heap)
        for i in range(len(points)):
            heapq.heappush(heap, (-((points[i][0])**2 + (points[i][1])**2)**(1/2), points[i]))
            if len(heap) > k:
                heapq.heappop(heap)
        return [point for dis, point in heap]
            

