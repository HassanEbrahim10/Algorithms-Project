from tromino import Tromino

def initialize_board(n, missingRow, missingCol):

    if n > 1:
        size = 2**n

        if not (0 <= missingRow < size and 0 <= missingCol < size):
            raise ValueError("Invalid missing cell coordinates!")

        board = [[0 for col in range(size)]
                for row in range(size)]

        board[missingRow][missingCol] = -1

    else:
        raise ValueError("n should be greater that 1 !")
    return board


def place_tromino(board, trominos, positions, color):

    id = len(trominos) + 1

    tromino = Tromino(id, positions, color)

    for row, col in positions:
        board[row][col] = id
    
    trominos.append(tromino)

def get_quadrant(size, row, col, missingRow, missingCol):

    half = size // 2
    midRow = row + half
    midCol = col + half

    if missingRow < midRow :
        if missingCol < midCol :
            return 0
        else:
            return 1

    else:
        if missingCol >= midCol:
            return 3
        else:
            return 2


def solve(board, trominos, size, row, col, missingRow, missingCol):

    # Base Case
    if size == 2:
        # Case 1: Missing top-left
        if missingRow == row and missingCol == col:
            positions = [(row, col+1), (row+1, col), (row+1, col+1)]

        # Case 2: Missing top-right
        elif missingRow == row and missingCol == col+1:
            positions = [(row, col), (row+1, col), (row+1, col+1)]

        # Case 3: Missing bottom-left
        elif missingRow == row+1 and missingCol == col:
            positions = [(row, col), (row, col+1), (row+1, col+1)]

        # Case 4: Missing bottom-right
        else:
            positions = [(row, col), (row, col+1), (row+1, col)]

        blockRow = row // 2
        blockCol = col // 2

        if (blockRow + blockCol) % 2 == 0:
            color = "Green"

        else:
            color = "Yellow"
            
        place_tromino(board, trominos, positions, color)

        return

    # Place Tromino at the center

    half = size // 2
    midRow = row + half
    midCol = col + half

    missing_quad = get_quadrant(size, row, col, missingRow, missingCol)

    central_tiles = [(midRow-1,midCol-1), 
                     (midRow-1, midCol), 
                     (midRow, midCol-1), 
                     (midRow, midCol)]

    positions = []
    for tile in central_tiles:
        if tile != central_tiles[missing_quad]:
            positions.append(tile)

    place_tromino(board, trominos, positions, "Blue")

    quadrant_starts = [(row, col),
                        (row, midCol),
                        (midRow, col),
                        (midRow, midCol)]

    for i in range(4):
        startRow, startCol = quadrant_starts[i]

        if i == missing_quad:
            solve(board, trominos, half, startRow, startCol, missingRow, missingCol)

        else:
            solve(board, trominos, half, startRow, startCol, central_tiles[i][0], central_tiles[i][1] )


# Find the neighbors for an existing tromino
def get_neighbors(board, tromino):

    size = len(board)
    neighbors = set()

    directions = [(-1,0), (1,0), (0,-1), (0,1)]

    for row, col in tromino.positions:
        for dr, dc in directions:

            newRow = row + dr
            newCol = col + dc

            if 0 <= newRow < size and 0 <= newCol < size:

                neighbor_id = board[newRow][newCol]

                if neighbor_id > 0 and neighbor_id != tromino.id:

                    neighbors.add(neighbor_id)

    return neighbors



def tileTromino (n, missingRow, missingCol):

    size = 2**n

    board = initialize_board(n, missingRow, missingCol)

    tiles = []

    solve(board, tiles, size, 0, 0, missingRow, missingCol)

    return tiles