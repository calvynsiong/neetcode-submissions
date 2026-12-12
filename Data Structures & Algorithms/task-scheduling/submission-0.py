class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        count = [0] * 26
        for task in tasks:
            count[ord(task) - ord('A')] += 1

        maxf = max(count)
        maxCount = 0
        for i in count:
            maxCount += 1 if i == maxf else 0

        time = (maxf - 1) * (n + 1) + maxCount
        return max(len(tasks), time)


        # count = Counter(tasks)
        # # Example Output: Counter({'a': 3, 'b': 2, 'c': 1})
        # maxHeap = [-c for c in count.values()]
        # heapq.heapify(maxHeap)
        # time = 0


        # q = deque() #queue to store pairs  (remaining_count_after_running, next_available_time).

        # while maxHeap or q:
        # # While there is an entry. execute it
        #     time += 1

        #     if not maxHeap: time = q[0][1]
        #     else:


        # return time

        