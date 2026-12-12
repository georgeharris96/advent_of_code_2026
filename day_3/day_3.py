# Advent of code 2026 day 3
import numpy as np

def load_input(file_path: str, test: bool = False):
    if test:
        clean_tree_map = [
            ['.', '#', '.', '.', '.'],
            ['.', '.', '.', '.', '#'],
            ['.', '.', '.', '.', '.'],
            ['#', '.', '.', '.', '.'],
            ['.', '.', '.', '#', '.']
            ]
    else:
        with open(file_path) as file:
            tree_map = file.read().splitlines()
        clean_tree_map = [list(line) for line in tree_map]

    clean_tree_map = np.where(np.array(clean_tree_map) == "#", 1, 0)

    return clean_tree_map


def shift_left(array, d, fill=0):
    out = np.full_like(array, fill)
    out[..., :-d] = array[..., d:]
    return out


def compare_two_rows(row_1: np.ndarray, row_2: np.ndarray):
    return row_1 * row_2


def compare_row_with_map(row, tree_map: np.ndarray):
    p = np.zeros(tree_map.shape)
    for idx, row_to_compare in enumerate(tree_map):
        p[idx] = row * row_to_compare
    return p


def calculate_p_for_all_rows(tree_map):
    p_dict = dict()
    for i, row in enumerate(tree_map):
        p_dict[i] = compare_row_with_map(row, tree_map[i+1:])
    return p_dict


def count_row_squares(p_values: list, tree_map: np.ndarray):
    squares = 0
    for t, p_value in enumerate(p_values):
        d = t + 1
        squares += sum(p_value * shift_left(p_value, d))
    return squares


def get_all_tree_postions(tree_map: np.ndarray):
    tree_positions = []
    for i, row in enumerate(tree_map):
        for j, value in enumerate(row):
            if value == 1:
                tree_positions.append((i, j))
    return tree_positions

def day_3_part_1():
    tree_map = load_input("day_3/input.txt", test=False)
    p_dict = calculate_p_for_all_rows(tree_map)
    squares = 0
    for i, _ in enumerate(tree_map):
        squares += count_row_squares(p_dict[i], tree_map[i])

    print(f"There are {int(squares)} squares in the grid")


def day_3_part_2():
    tree_map = load_input("day_3/input.txt", test=False)
    tree_positions = get_all_tree_postions(tree_map)
    squares = 0
    for p in tree_positions:
        for q in tree_positions:
            if p == q:
                continue
            else:
                delta_i = q[0]-p[0]
                delta_j = q[1]-p[1]
                r = (q[0]+delta_j, q[1]-delta_i)
                s = (r[0]-delta_i, r[1]-delta_j)
                if r in tree_positions and s in tree_positions:
                    squares += 1
    print(f"There are {int(squares/4)} squares in the grid")

day_3_part_1()
day_3_part_2()