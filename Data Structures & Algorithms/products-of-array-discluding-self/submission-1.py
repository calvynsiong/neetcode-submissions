class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        r = [1] * len(nums)
        prefix, postfix = 1,1


        for i in range(len(nums)):
            r[i] = prefix
            prefix *= nums[i]
        for i in range(len(nums)-1,-1,-1):
            r[i]*= postfix
            postfix *= nums[i]

        return r

    


        