class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        import heapq

        heap = [-x for x in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            largest = -heapq.heappop(heap)
            second = -heapq.heappop(heap)

            result = second - largest
            heapq.heappush(heap, result)
        return - heap[0]
        