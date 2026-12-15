class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_seen = defaultdict()
        col_seen = defaultdict()
        block_seen = defaultdict()

        for ROW in range(9):
            for COL in range(9):
                val = board[ROW][COL]

                if val == ".":
                    continue
                if (val in row_seen.get(ROW, [])
                or val in col_seen.get(COL, [])
                or val in block_seen.get((ROW // 3, COL // 3), [])):
                    return False

                row_seen.setdefault(ROW, []).append(val)
                col_seen.setdefault(COL, []).append(val)
                block_seen.setdefault((ROW // 3, COL // 3), []).append(val)
        return True
        