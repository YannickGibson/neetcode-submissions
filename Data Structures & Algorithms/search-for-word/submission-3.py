class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = set()

        def dfs(x, y, i):
            if x < 0 or y < 0 or y >= len(board) or x >= len(board[0]):
                return False

            if (x, y) in visited or board[y][x] != word[i]:
                return False

            if i + 1 == len(word):
                return True

            visited.add((x, y))

            found = (
                dfs(x + 1, y, i + 1) or
                dfs(x, y + 1, i + 1) or
                dfs(x - 1, y, i + 1) or
                dfs(x, y - 1, i + 1)
            )

            visited.remove((x, y))
            return found

        for y in range(len(board)):
            for x in range(len(board[0])):
                if dfs(x, y, 0):
                    return True

        return False