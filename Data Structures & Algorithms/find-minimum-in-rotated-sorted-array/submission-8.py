class Solution:
    def findMin(self, nums: List[int]) -> int:

        l, r = 0, len(nums)-1

        ans = nums[l]
        while l<r:
            mid = (l+r)//2

            if nums[r] > nums[mid]:
                r = mid
            else: l = mid+1
            # ans = min(ans,nums[mid])
        
        return nums[l]



        