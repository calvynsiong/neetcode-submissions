class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        maxCount, numSet = 0, set(nums)

       

        
        for n in numSet:
            if (n-1) in numSet: continue
            currMaxCount = 1
            while (n+currMaxCount) in numSet:
                currMaxCount += 1
            maxCount = max(currMaxCount, maxCount)


        return maxCount
        