class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])
        col_list=[[] for _ in range(cols)]
        for r in range(rows):
            row_set=set()
            for c in range(cols):
                if board[r][c]==".":
                    continue
                if board[r][c] in row_set:
                    return False
                row_set.add(board[r][c])

                col_list[c].append(board[r][c])
        if any(len(sub) != len(set(sub)) for sub in col_list):
            return False
        
        for r in range(0, rows, 3):
            for c in range(0, cols, 3):
                seen = set()
                for dr in range(3):
                    for dc in range(3):
                        if board[r + dr][c + dc]==".":
                            continue
                        if board[r + dr][c + dc] in seen:
                            return False
                        seen.add(board[r + dr][c + dc])
        return True

