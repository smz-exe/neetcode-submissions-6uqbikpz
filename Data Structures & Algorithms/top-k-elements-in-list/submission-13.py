import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        min_heap = []

        for num in nums:
            counter[num] = 1 + counter.get(num, 0)
        
        for num, count in counter.items():
            heapq.heappush(min_heap, (count, num))

            if len(min_heap) > k:
                heapq.heappop(min_heap)

        res = []

        for _ in range(k):
            res.append(heapq.heappop(min_heap)[1])
        
        return res
