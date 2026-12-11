class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        complementMap = {}

        for i in range(len(nums)):
            number = nums[i]
            if target - number in complementMap:
                return [complementMap[target-number],i]
            else:
                complementMap[number] = i
        