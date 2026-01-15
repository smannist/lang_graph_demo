
def read_int(prompt: str) -> int:
    while True:
        s = input(prompt).strip()
        try:
            return int(s)
        except ValueError:
            print("Please enter an integer.")


def read_mode() -> int:
    while True:
        mode = read_int("Choose mode (1=add, 2=multiply, 3=divide): ")
        if 1 <= mode <= 3:
            return mode
        print("Mode must be 1, 2, or 3.")