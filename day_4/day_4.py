# Advent of code 2026 day 4


def load_input(file_path: str, test: bool = False) ->list[str]:
    if test:
        barcodes = [
            "rgbrgbrgbr",
            "?rv",
            "o??v???y",
            "??bg?v??",
            "??b?????",
            "???",
        ]
    else:
        with open(file_path) as file:
            barcodes = file.readlines()
    return [barcode.replace("\n", "") for barcode in barcodes]


def process_barcode(barcode: str):

    for length in range(1, len(barcode) + 1):
        slots = [None for _ in range(length)]
        clash = False

        for position, colour in enumerate(barcode):

            if colour == "?":
                continue
            instruction = position % length
            if not slots[instruction]:
                slots[instruction] = colour
            elif slots[instruction] != colour:
                clash = True
                break
        if not clash:
            return length


def find_minimum_instruction_length(barcode: str):
    barcode_length = len(barcode)
    instruction_lengths = dict()
    substring = ""
    for i, instruction in enumerate(barcode):
        substring += instruction
        testing = substring * (round(barcode_length/(i+1)+1))

        if barcode in testing:
            instruction_lengths[substring] = len(substring)
    
    return min(instruction_lengths.values())


def day_4_part_1():
    barcodes = load_input("day_4/input.txt")
    total_instruction_lengths = 0
    for barcode in barcodes:
        total_instruction_lengths += process_barcode(barcode)
    print(f"The total required instruction lengths are: {total_instruction_lengths}")

def day_4_part_2():
    barcodes = load_input("day_4/input.txt")
    full_barcode = "".join(barcodes)
    print(process_barcode(full_barcode))

day_4_part_1()
day_4_part_2()