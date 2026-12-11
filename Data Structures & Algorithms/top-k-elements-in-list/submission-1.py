class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        map = {}
        

        for number in nums:
            map[number] = map.get(number,0) + 1

        arr = []

        for number, count in map.items():
            arr.append([count, number])

        arr.sort()

        ans = []

        for i in range(0,k):
            ans.append(arr.pop()[1])

        return ans

        