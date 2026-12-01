from pathlib import Path

INPUT_DIR = Path(__file__).resolve().parent / "inputs"


def read_input(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        return content


def day_1_solution(input):
    input_list = [int(x.strip()) for x in input.split("\n")]
    freq = {}
    for i in input_list:
        freq[i] = freq.get(i, 0) + 1

    counts = list(zip(freq.values(), freq.keys()))
    counts.sort(reverse=True)
    top = counts[:3]
    top_res = 1
    for _, id in top:
        top_res *= id

    bottom = counts[-3:]
    bottom_res = 1
    for _, id in bottom:
        bottom_res *= id
    return top_res, bottom_res


def main():
    print("hello world from main")
    day_1_input = read_input(INPUT_DIR / "day1.txt")
    print(day_1_solution(day_1_input))


if __name__ == "__main__":
    print("hello world")
    main()
