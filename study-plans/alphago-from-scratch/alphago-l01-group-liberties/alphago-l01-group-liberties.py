import numpy as np

def go_group_liberties(board: list, row: int, col: int) -> tuple:

    board = np.array(board)

    rows, cols = board.shape

    color = board[row][col]

    group = set()
    liberties = set()

    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    def dfs(r, c):

        if (r, c) in group:
            return

        group.add((r, c))

        for dr, dc in directions:

            nr = r + dr
            nc = c + dc

            if 0 <= nr < rows and 0 <= nc < cols:

                if board[nr][nc] == color:
                    dfs(nr, nc)

                elif board[nr][nc] == 0:
                    liberties.add((nr, nc))

    dfs(row, col)

    group = sorted([list(x) for x in group])
    liberties = sorted([list(x) for x in liberties])

    return group, liberties