class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        complementMap = {}

        for i in range(len(nums)):
            if target - nums[i] in complementMap:
                return [complementMap[target-nums[i]],i]
            else:
                complementMap[nums[i]] = i
        