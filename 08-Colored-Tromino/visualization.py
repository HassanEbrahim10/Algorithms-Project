import matplotlib.pyplot as plt
from matplotlib.pyplot import Rectangle


def display_board(n, trominos, missingRow, missingCol):

    size = 2**n

    fig, ax = plt.subplots()

    # Draw X on the missing cell
    ax.text(missingCol + 0.5, missingRow + 0.5, 'X', fontsize= 100/size, ha='center', va='center', color='red')

    for tromino in trominos:

        for row, col in tromino.positions:
                
            rectangle = Rectangle(
                (col, row),
                1, 1,
                facecolor= tromino.color,
                edgecolor="black"
                )

            ax.add_patch(rectangle)

    ax.set_xlim(0, size)
    ax.set_ylim(0, size)

    ax.set_aspect("equal")
    ax.invert_yaxis()

    ax.set_xticks(range(size + 1))
    ax.set_yticks(range(size + 1))

    plt.title("Tromino Tiling")
    plt.show()
