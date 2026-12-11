class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        # max heap
        stones = [-s for s in stones]

        heapq.heapify(stones)

        while len(stones) > 1:
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)


            # If second is smaller than the first (greater because both are negative)
            if abs(second) < abs(first):
                # push the difference (remaining stone) back to heap
                heapq.heappush(stones, first - second)

        
        stones.append(0)

        return abs(stones[0])
        