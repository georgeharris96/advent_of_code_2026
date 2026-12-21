# Advent of code 2026 day 5
from itertools import product
import re

def load_input(file_path: str, test: bool = False) -> list:
    if test:
        buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    else:
        with open(file_path) as file:
            buttons = file.readlines()[0]
    return buttons.split(" ")


def find_combinations(buttons: list, n_presses: int) -> list:
    possible_combinations = []
    buttons = list(dict.fromkeys(buttons))
    for n in range(n_presses+1):
        for seq in product(buttons, repeat=n):
            possible_combinations.append(seq)
    return possible_combinations


def append_to_display(number_on_display: str, number_to_append: str) -> str:
    if number_on_display == "0":
        return number_to_append
    else:
        return number_on_display + number_to_append


def multiply_display_number(number_on_display: str, number_to_multiply: str) -> str:
    return str(int(number_on_display) * int(number_to_multiply))


def divide_display_number(number_on_display: str, number_to_divide: str) -> str:
    return str(int(number_on_display) // int(number_to_divide))


def replace_numbers_on_display(number_on_display:str, number_to_replace: str, replacement: str) -> str:
    return number_on_display.replace(number_to_replace, replacement)


def octal_representation(number_on_display: str) -> str:
    return oct(int(number_on_display))[2:]


def backspace(number_on_display: str) -> str:
    if len(number_on_display) == 1:
        return "0"
    else:
        return number_on_display[:-1]


def process_button(button_press, number_on_display) -> str:
    button_text = re.search(r"[^\d\[\]]+(?=[^\[\]]*\])", button_press)
    button_text = button_text.group(0) if button_text else ""
    button_numbers = re.findall(r"\d(?=[^\[\]]*\])", button_press)

    if button_text == "":
        number_on_display = append_to_display(number_on_display, button_numbers[0])
    if button_text == "*":
        number_on_display = multiply_display_number(number_on_display, button_numbers[0])
    if button_text == "/":
        number_on_display = divide_display_number(number_on_display, button_numbers[0])
    if button_text == "->":
        number_on_display = replace_numbers_on_display(number_on_display, button_numbers[0], button_numbers[1])
    if button_text == "oct":
        number_on_display = octal_representation(number_on_display)
    if button_text == "bksp":
        number_on_display = backspace(number_on_display)
    return number_on_display


def day_5_part_1():
    buttons = load_input("day_5/input.txt", test=False)
    all_possible_instructions = find_combinations(buttons, 3)
    print(f"Created a total of {len(all_possible_instructions)} combinations")
    
    display_numbers = list()
    for instruction_set in all_possible_instructions:
        number_on_display = "0"
        for instruction in instruction_set:
            number_on_display = process_button(instruction, number_on_display)
        display_numbers.append(number_on_display)
    display_numbers = set([int(number) for number in display_numbers])
    print(f"The sum of the different display numbers is: {sum(display_numbers)}")

def day_5_part_2():
    buttons = load_input("day_5/input.txt", test=False)
    number_on_display = "0"
    seen = set(["0"])
    frontier = ["0"]

    while frontier:
        next_frontier = []

        for number in frontier:
            for button in buttons:
                new_display_number = process_button(button, number)

                if int(new_display_number) > 9999 or new_display_number in seen:
                    continue 
                else:
                    next_frontier.append(new_display_number)
                    seen.add(new_display_number)
        frontier = next_frontier

    sum_of_reachable_numbers = sum([int(number) for number in seen])
    print(f"The sum of the reachable numbers is: {sum_of_reachable_numbers}")

day_5_part_1()
day_5_part_2()