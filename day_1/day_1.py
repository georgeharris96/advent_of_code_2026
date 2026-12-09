# Advent of code 2026 day 1
from collections import Counter
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "input.txt"


def load_input(file_path: str, test: bool = False) -> list:
    if test:
        return [
            57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 
            43, 78, 57, 45, 57, 76, 43, 43, 76
            ]
    with open(file_path) as file:
        id_numbers = file.readlines()
    return [int(id_number.strip("\n")) for id_number in id_numbers]


def find_n_most_common(id_numbers: list, n: int) -> list:
    return [id for id, _ in Counter(id_numbers).most_common(n)]


def find_n_least_common(id_numbers: list, n: int) -> list:
    id_number_counter = Counter(id_numbers)
    return [id for id, _ in Counter(id_numbers).most_common(len(list(id_number_counter.keys())))[-n:]]


def day_1_part_1() -> int:
    id_numbers = load_input(INPUT_PATH)
    most_common_id_numbers = find_n_most_common(id_numbers=id_numbers, n=3)
    final_answer = 1
    for number in most_common_id_numbers:
        final_answer *= number
    return final_answer


def day_1_part_2():
    id_numbers = load_input(INPUT_PATH)
    least_common_id_numbers = find_n_least_common(id_numbers=id_numbers, n=3)
    final_answer = 1
    for number in least_common_id_numbers:
        final_answer *= number
    return final_answer


print(f"The answer to day 1 part 1 is: {day_1_part_1()}")
print(f"The answer to day 1 part 1 is: {day_1_part_2()}")