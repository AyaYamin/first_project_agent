from functions.run_python_file import run_python_file


def print_result(title, result):
    print(f"=== {title} ===")
    print(result)
    print()


def main():
    print_result(
        "main.py",
        run_python_file("calculator", "main.py"),
    )

    print_result(
        'main.py "3 + 5"',
        run_python_file("calculator", "main.py", ["3 + 5"]),
    )

    print_result(
        "tests.py",
        run_python_file("calculator", "tests.py"),
    )

    print_result(
        "../main.py",
        run_python_file("calculator", "../main.py"),
    )

    print_result(
        "nonexistent.py",
        run_python_file("calculator", "nonexistent.py"),
    )

    print_result(
        "lorem.txt",
        run_python_file("calculator", "lorem.txt"),
    )


if __name__ == "__main__":
    main()
