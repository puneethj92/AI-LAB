class PuzzleNode:
    def __init__(self, board, parent=None, action="", depth=0):
        self.board = board
        self.parent = parent
        self.action = action
        self.depth = depth

    def find_blank(self):
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == 0:
                    return i, j

    def generate_children(self):
        children = []
        r, c = self.find_blank()
        moves = [(-1, 0, "UP"), (1, 0, "DOWN"), (0, -1, "LEFT"), (0, 1, "RIGHT")]

        for dr, dc, move_name in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 3 and 0 <= nc < 3:
                new_board = [row[:] for row in self.board]
                new_board[r][c], new_board[nr][nc] = new_board[nr][nc], new_board[r][c]
                children.append(PuzzleNode(new_board, self, f"Slide {new_board[r][c]} {move_name}", self.depth + 1))

        return children

def board_to_tuple(board):
    return tuple(tuple(row) for row in board)

def dfs(initial_board, goal_board, max_depth=20):
    start_node = PuzzleNode(initial_board)
    stack = [start_node]
    visited = set()

    while stack:
        curr = stack.pop()

        if curr.board == goal_board:
            return curr

        state = board_to_tuple(curr.board)

        if state in visited:
            continue

        visited.add(state)

        if curr.depth < max_depth:
            for child in reversed(curr.generate_children()):
                if board_to_tuple(child.board) not in visited:
                    stack.append(child)

    return None

def print_path(node):
    path = []
    while node:
        path.append(node)
        node = node.parent

    path.reverse()

    for step, node in enumerate(path):
        print(f"Step {step}:")
        for row in node.board:
            print(row)
        if node.action:
            print("Action:", node.action)
        print()

if __name__ == "__main__":
    initial_board = [[1, 2, 3], [0, 4, 6], [7, 5, 8]]
    goal_board = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]

    result = dfs(initial_board, goal_board)

    if result:
        print("Goal Found!")
        print("Depth:", result.depth)
        print_path(result)
    else:
        print("No Solution Found")
