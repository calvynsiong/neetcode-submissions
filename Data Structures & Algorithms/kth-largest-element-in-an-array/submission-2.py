class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        # MaxHeap
        maxHeap = [-n for n in nums]
        heapq.heapify(maxHeap)

        while k > 1:
            k-=1
            heapq.heappop(maxHeap)

        return -heapq.heappop(maxHeap)
        