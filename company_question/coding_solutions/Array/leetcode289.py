
# LeetCode 289: Game of Life
#
# According to Wikipedia's article:
# The Game of Life is a cellular automaton where cells are either
# alive (1) or dead (0).
#
# Rules:
# 1. Any live cell with fewer than 2 live neighbors dies (underpopulation).
# 2. Any live cell with 2 or 3 live neighbors survives.
# 3. Any live cell with more than 3 live neighbors dies (overpopulation).
# 4. Any dead cell with exactly 3 live neighbors becomes alive (reproduction).
#
# Example 1:
# Input:
# board = [
#     [0, 1, 0],
#     [0, 0, 1],
#     [1, 1, 1],
#     [0, 0, 0]
# ]
#
# Output:
# [
#     [0, 0, 0],
#     [1, 0, 1],
#     [0, 1, 1],
#     [0, 1, 0]
# ]
#
# Example 2:
# Input:
# board = [[1, 1], [1, 0]]
#
# Output:
# [[1, 1], [1, 1]]
#
# Constraints:
# 1 <= m, n <= 25
# board[i][j] is either 0 or 1.
#
# Follow-up:
# Could you solve it in-place without using extra memory?

from typing import List

class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        m, n = len(board), len(board[0])

        # Step 1: Calculate live neighbors
        for i in range(m):
            for j in range(n):
                live = 0

                # Check all 8 neighboring cells
                for x in range(max(0, i - 1), min(m, i + 2)):
                    for y in range(max(0, j - 1), min(n, j + 2)):

                        # abs() helps identify original live cells
                        if (x, y) != (i, j) and abs(board[x][y]) == 1:
                            live += 1

                # Live cell dies
                if board[i][j] == 1 and (live < 2 or live > 3):
                    board[i][j] = -1

                # Dead cell becomes alive
                elif board[i][j] == 0 and live == 3:
                    board[i][j] = 2

        # Step 2: Update the board with final states
        for i in range(m):
            for j in range(n):
                if board[i][j] == -1:
                    board[i][j] = 0

                elif board[i][j] == 2:
                    board[i][j] = 1

# Example execution
board = [
    [0, 1, 0],
    [0, 0, 1],
    [1, 1, 1],
    [0, 0, 0]
]

Solution().gameOfLife(board)

print(board)

# Output:
# [
#     [0, 0, 0],
#     [1, 0, 1],
#     [0, 1, 1],
#     [0, 1, 0]
# ]
