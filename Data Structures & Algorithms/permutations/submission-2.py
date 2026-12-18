class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        def backtrack(res, perm, nums,pick):

            if len(perm)==len(nums): 
                # add copy of permutation array
                res.append(perm[:])
                return

            for i in range(len(nums)):
                # if value is false, it has not been used and can proceed
                if not pick[i]:
                    perm.append(nums[i])
                    pick[i]=True
                    backtrack(res,perm,nums,pick)
                    perm.pop()
                    pick[i]=False

        res = []
        backtrack(res,[], nums, [False]*len(nums))
        return res
        