class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def count(l):
            if any([n > 1 for ch, n in Counter(l).items() if ch != "."]):
                return False
            return True

        def row(i):
            r = board[i]
            return count(r)

        def col(j):
            c = [board[i][j] for i in range(9)]
            return count(c)
        
        def box(bi, bj):
            b = []
            for i in range(bi, bi+3):
                for j in range(bj, bj+3):
                    b.append(board[i][j])
            return count(b)
        
        for x in range(9):
            if not row(x):
                return False
            if not col(x):
                return False
            if x % 3 == 0:
                for y in range(0, 9, 3):
                    if not box(x, y):
                        return False
        return True