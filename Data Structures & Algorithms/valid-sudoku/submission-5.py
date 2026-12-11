class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        

        for r in board:
            rowSet = set()
            for c in r:
                if c == ".": continue
                if c in rowSet: return False
                rowSet.add(c)

        for i in range(len(board[0])):
            colSet = set()
            for r in board:
                if r[i] == ".": continue
                if r[i] in colSet: return False
                colSet.add(r[i])

        for square in range(9):
            sqSet = set()
            # 0,1,2 will be 0 + i/j, 3,4,5 will be 1 + i/j, 6,7,8 will be 2+i
            for i in range(3):
                for j in range(3):
                    row = (square//3) * 3 + i
                    col = (square%3) * 3 + j
                    if board[row][col] == ".": continue
                    if board[row][col] in sqSet: return False
                    sqSet.add(board[row][col])

        return True



        # board=[ [".",".",".",".","5",".",".","1","."],
        #         [".","4",".","3",".",".",".",".","."],
        #         [".",".",".",".",".","3",".",".","1"],
        #         ["8",".",".",".",".",".",".","2","."],
        #         [".",".","2",".","7",".",".",".","."],
        #         [".","1","5",".",".",".",".",".","."],
        #         [".",".",".",".",".","2",".",".","."],
        #         [".","2",".","9",".",".",".",".","."],
        #         [".",".","4",".",".",".",".",".","."]]
