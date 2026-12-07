class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        q = deque([])
        fresh = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r, c))

        minutes = 0
        while fresh > 0 and q:
            for _ in range(len(q)):
                r, c = q.popleft()

                nei = [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]

                for a, b in nei:
                    if (
                        a in range(ROWS) and
                        b in range(COLS) and
                        grid[a][b] == 1
                    ):
                        grid[a][b] = 2
                        fresh -= 1
                        q.append((a, b))

            minutes += 1

        return minutes if fresh == 0 else -1






