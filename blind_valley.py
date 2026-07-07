import sys

def read_input(filepath):
    """
    Reads the input file and separates the constraints from the game board.

    :param filepath: the path to the input file
    :return: A tuple containing the game board and a dictionary of constraints
    """
    with open(filepath, "r") as input_file:
        lines = input_file.readlines()

    constraints = {
        "row_H": [int(x) for x in lines[0].split()],
        "row_B": [int(x) for x in lines[1].split()],
        "col_H": [int(x) for x in lines[2].split()],
        "col_B": [int(x) for x in lines[3].split()]
    }

    board = []
    for i in range(4, len(lines)):
        if lines[i].strip():
            board.append(lines[i].split())

    return board, constraints

def find_tiles(board):
    """
    Scans the game board to identify the domino tiles.

    :param board: the 2D game board
    :return: A list of tuples, where each tuple contains the coordinates of a domino and its orientation
    """
    tiles = []
    for r in range(len(board)):
        for c in range(len(board[r])):
            if board[r][c] == "L":
                tiles.append(((r, c), (r, c + 1), "LR"))
            elif board[r][c] == "U":
                tiles.append(((r, c), (r + 1, c), "UD"))

    return tiles

def control(board):
    """
    Ensures no two identical poles are adjacent.

    :param board: the current 2D game board
    :return: False if an adjacency rule is violated, True otherwise
    """
    for r in range(len(board)):
        for c in range(len(board[r])):
            val = board[r][c]
            if val == "H" or val == "B":
                # Check the right adjacent cell
                if c + 1 < len(board[r]) and board[r][c + 1] == val:
                    return False
                # Check the bottom adjacent cell
                if r + 1 < len(board) and board[r + 1][c] == val:
                    return False
    return True

def control_h_b(board, constraints):
    """
    Validates if the current board satisfies the specific count constraints.

    :param board: the current 2D game board
    :param constraints: the constraints
    :return: True if all row and column constraints are met, False otherwise
    """
    # Check row constraints for H
    for row_idx, target_h in enumerate(constraints["row_H"]):
        if target_h != -1 and board[row_idx].count("H") != target_h:
            return False

    # Check row constraints for B
    for row_idx, target_b in enumerate(constraints["row_B"]):
        if target_b != -1 and board[row_idx].count("B") != target_b:
            return False

    # Check column constraints for H
    for col_idx, target_h in enumerate(constraints["col_H"]):
        if target_h != -1:
            count_h = sum(1 for r in range(len(board)) if board[r][col_idx] == "H")
            if count_h != target_h:
                return False

    # Check column constraints for B
    for col_idx, target_b in enumerate(constraints["col_B"]):
        if target_b != -1:
            count_b = sum(1 for r in range(len(board)) if board[r][col_idx] == "B")
            if count_b != target_b:
                return False

    return True


def fixer(i, board, constraints, tiles):
    """
    A recursive backtracking algorithm to solve the domino puzzle.

    :param i: the current index of the tile
    :param board: the current 2D game board
    :param constraints: the constraints
    :param tiles: the list of identified domino tiles with their coordinates
    :return: True if a valid solution is found for all tiles, False otherwise
    """
    if i == len(tiles):
        if control(board) and control_h_b(board, constraints):
            return True
        return False

    coord1, coord2, domino_type = tiles[i]
    r1, c1 = coord1
    r2, c2 = coord2

    board[r1][c1] = "B"
    board[r2][c2] = "H"
    if control(board):
        if fixer(i + 1, board, constraints, tiles):
            return True

    board[r1][c1] = "H"
    board[r2][c2] = "B"
    if control(board):
        if fixer(i + 1, board, constraints, tiles):
            return True

    board[r1][c1] = "N"
    board[r2][c2] = "N"
    if control(board):
        if fixer(i + 1, board, constraints, tiles):
            return True

    if domino_type == "LR":
        board[r1][c1] = "L"
        board[r2][c2] = "R"
    else:
        board[r1][c1] = "U"
        board[r2][c2] = "D"

    return False

def main():
    if len(sys.argv) < 3:
        print("ERROR: Not enough arguments")
        return

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    board, constraints = read_input(input_file)
    tiles = find_tiles(board)
    is_solved = fixer(0, board, constraints, tiles)

    with open(output_file, "w") as f_out:
        if is_solved:
            for row in board:
                f_out.write(" ".join(row) + "\n")
        else:
            f_out.write("No solution found.\n")


if __name__ == "__main__":
    main()