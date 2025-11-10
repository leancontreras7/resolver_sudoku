sudoku = [
    [0, 0, 1, 2, 8, 5, 7, 0, 0],
    [2, 0, 0, 0, 1, 0, 0, 0, 3],
    [0, 0, 0, 7, 0, 3, 0, 0, 0],
    [4, 0, 2, 3, 0, 8, 9, 0, 7],
    [3, 9, 0, 0, 0, 0, 0, 8, 5],
    [7, 0, 5, 9, 0, 6, 3, 0, 4],
    [0, 0, 0, 8, 0, 2, 0, 0, 0],
    [6, 0, 0, 0, 7, 0, 0, 0, 9],
    [0, 0, 3, 5, 6, 9, 4, 0, 0]
]


def print_sudoku(sudoku):
    for l in sudoku:
        print(l)
    print()


def encontrar_coordenada_grid(val):
    if val <= 2:
        return 0

    elif val <= 5:
        return 1

    else:
        return 2


def obtener_grid_para_celda(x, y, sudoku):
    subgrid_col = encontrar_coordenada_grid(x)
    subgrid_fila = encontrar_coordenada_grid(y)

    grid = []
    for fila in sudoku[subgrid_fila * 3: subgrid_fila + 3]:
        for col in fila[subgrid_col * 3: subgrid_col + 3]:
            grid.append(col)

    return grid


def es_posible(x, y, v, sudoku):
    # Revisar la fila
    if v in sudoku[y]:
        return False

    # Revisar la columna
    col = [fila[x] for fila in sudoku]
    if v in col:
        return False

    # Revisar sub grid 3x3
    grid3x3 = obtener_grid_para_celda(x, y, sudoku)
    if v in grid3x3:
        return False

    return True


def resolver_sudoku(sudoku):
    for y in range(9):
        for x in range(9):
            if sudoku[y][x] == 0:
                for valor in range(1, 10):
                    if es_posible(x, y, valor, sudoku):
                        sudoku[y][x] = valor
                        if resolver_sudoku(sudoku):
                            return True
                        sudoku[y][x] = 0
                return False
    print_sudoku(sudoku)
    return True


resolver_sudoku(sudoku)
