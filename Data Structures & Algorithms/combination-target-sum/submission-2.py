class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res= []
        nums.sort()


        def dfs(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return
            
            for j in range(i, len(nums)):
                # Do not continue loop
                if total + nums[j] > target: return

                # Add continuous loop and current tally
                cur.append(nums[j])
                dfs(j, cur, total + nums[j])

                # Remove last element for next part of for loop
                cur.pop()


        dfs(0,[],0)


        return res



        
        