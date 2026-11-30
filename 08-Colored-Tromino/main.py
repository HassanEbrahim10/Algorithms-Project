from tiling import tileTromino
from visualization import display_board


def main():

    n = int(input("Enter value of n: "))

    missingRow, missingCol = map(
        int, input("Enter missing tile coordinates (row, col): ").split()
    )

    trominos = tileTromino(n, missingRow, missingCol)

    print("Number of Trominos:", len(trominos))

    for tromino in trominos:
        print("ID:", tromino.id,
              "Positions:", tromino.positions,
              "Color:", tromino.color)

    display_board(n, trominos, missingRow, missingCol)


if __name__ == "__main__":
    main()