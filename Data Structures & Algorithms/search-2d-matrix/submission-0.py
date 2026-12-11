class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        

        row = 0


        for i,r in enumerate(matrix):
            row = i
            if r[-1] > target: break
            elif r[-1] == target: return True


        l,r = 0, len(matrix[row])

        while l < r:
            mid = (l+r)//2

            if target == matrix[row][mid]: return True
            elif target > matrix[row][mid]: l = mid + 1
            else: r = mid

        return False 