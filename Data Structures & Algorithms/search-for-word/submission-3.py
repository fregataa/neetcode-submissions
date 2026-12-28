class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if len(word) > len(board) * len(board[0]):
            return False
        board_frequencies = Counter(char for row in board for char in row)
        word_frequencies = Counter(word)
        for char, count in word_frequencies.items():
            if count > board_frequencies[char]:
                return False

        def dfs(curr_word, curr_coord, visited):
            if curr_word == word:
                return True
            i, j = curr_coord
            for ni, nj in ((i-1, j), (i+1, j),(i, j-1),(i, j+1)):
                if 0 <= ni < len(board) and 0 <= nj < len(board[0]) and (ni, nj) not in visited:
                    next_ch = word[len(curr_word)]
                    if board[ni][nj] == next_ch:
                        ncoord = (ni, nj)
                        visited.add(ncoord)
                        res = dfs(curr_word + board[ni][nj], ncoord, visited)
                        if res:
                            return True
                        visited.remove(ncoord)
            return False
        
        for i, row in enumerate(board):
            for j, ch in enumerate(row):
                if ch == word[0]:
                    coord = (i, j)
                    if dfs(ch, coord, {coord}):
                        return True
        return False