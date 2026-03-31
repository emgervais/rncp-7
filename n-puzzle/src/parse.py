import sys
from src.utils import invalid
RED = "\033[91m"
RESET = "\033[0m"

class ParseError(Exception):
    def __init__(self, message):
        self.message = f"\033[91mInvalid map: {message}\033[0m"
        super().__init__(self.message)

def parse_map(data: str) -> list[list[int]]:
    lines = []
    for line in data.splitlines():
        clean_line = line.split('#')[0].strip()
        if clean_line:
            lines.append(clean_line)

    try:
        size = int(lines[0])
        if size < 3:
            raise ParseError("Size must be at least 3")
        if size > 100:
            raise ParseError("Size must be not more than 100")
    except ValueError:
        raise ParseError("First line must be puzzle size")

    lines = lines[1:]

    if len(lines) != size:
        raise ParseError(f"Expected {size} rows, got {len(lines)}")

    map = []
    for line in lines:
        try:
            row = [int(x) for x in line.split()]
            if len(row) != size:
                raise ParseError(f"Expected {size} numbers per row")
            map.append(row)
        except ValueError:
            raise ParseError("Invalid char in map")

    valid_numbers = set(range(size * size))
    found_numbers = set()
    for row in map:
        for num in row:
            if num in found_numbers:
                raise ParseError(f"Duplicate number: {num}")
            found_numbers.add(num)

    if found_numbers != valid_numbers:
        raise ParseError("Missing numbers")

    return map

def open_parse(file: str) -> list[list[int]]:
    try:
        with open(file) as f:
            map = parse_map(f.read())
        if invalid(map):
            print_error("Invalid map")
    except FileNotFoundError:
        print_error("File not found")
    except IsADirectoryError:
        print_error("File is a directory")
    except PermissionError:
        print_error("Permission denied")
    except ParseError as e:
        print_error(str(e))
    except OSError as e:
        print_error(f"OS error: {e}")
    return map


def print_error(message: str, exit_code: int = 1) -> None:
    print(f"{RED}Error: {message}{RESET}", file=sys.stderr)
    sys.exit(exit_code)
