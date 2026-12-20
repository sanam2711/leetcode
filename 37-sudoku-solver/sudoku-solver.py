
class Solution(object):
    def solveSudoku(self, board):
        row=[set() for _ in range(9)]
        col=[set() for _ in range(9)]
        box=[set() for _ in range(9)]
        empty = []
        for r in range(9):
            for c in range(9):
                if board[r][c]=='.':
                    empty.append((r,c))
                else:
                    num=board[r][c]
                    box_index=(r//3)*3+(c//3)
                    row[r].add(num)
                    col[c].add(num)
                    box[box_index].add(num)
        def backtrack(index):
            if index==len(empty):
                return True
            r,c=empty[index]
            box_index=(r//3)*3+(c//3)
            for num in "123456789":
                if(num not in row[r] and num not in col[c] and num not in box[box_index]):
                    board[r][c]=num
                    row[r].add(num)
                    col[c].add(num)
                    box[box_index].add(num)
                    if backtrack(index+1):
                        return True
                    board[r][c]='.'
                    row[r].remove(num)
                    col[c].remove(num)
                    box[box_index].remove(num)
            return False
        backtrack(0)
