class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        import heapq
        count_map = {}
        for num in nums:
            count_map[num] = count_map.get(num, 0) + 1
        
        heap = []
        heapq.heapify(heap)
        for num, count in count_map.items():
            heapq.heappush(heap, (count, num))
            if len(heap) > k:
                heapq.heappop(heap)
        return [num for count, num in heap]