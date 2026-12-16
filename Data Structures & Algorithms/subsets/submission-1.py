class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def dfs(i):
            # If index bigger than list, stop and append to result
            if i>= len(nums):
                res.append(subset.copy())
                return
            # Choice 1 (aooend number and recurse to next index, then pop for backtrack)
            subset.append(nums[i])
            dfs(i+1)
            subset.pop()
            # Choice 2, skip current number and recurse to next index
            dfs(i+1)

        dfs(0)

        return res
        