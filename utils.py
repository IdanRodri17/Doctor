def get_valid_int(prompt, min_val=None, max_val=None):
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"  ⚠ Must be at least {min_val}")
                continue
            if max_val is not None and value > max_val:
                print(f"  ⚠ Must be at most {max_val}")
                continue
            return value
        except ValueError:
            print("  ⚠ Please enter a valid number")


def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ⚠ This field cannot be empty")


def print_table(headers, rows):
    if not rows:
        print("  No data found.")
        return

    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, val in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(val)))

    header_line = " | ".join(h.ljust(col_widths[i]) for i, h in enumerate(headers))
    print(f"  {header_line}")
    print(f"  {'-' * len(header_line)}")

    for row in rows:
        row_line = " | ".join(str(v).ljust(col_widths[i]) for i, v in enumerate(row))
        print(f"  {row_line}")

    print(f"\n  ({len(rows)} rows)")


def get_optional_int(prompt, min_val=None, max_val=None):
    """Get an integer, or None if user presses Enter to skip."""
    while True:
        value = input(prompt).strip()
        if not value:
            return None  # User pressed Enter → skip

        try:
            num = int(value)
            if min_val is not None and num < min_val:
                print(f"  ⚠ Must be at least {min_val}")
                continue
            if max_val is not None and num > max_val:
                print(f"  ⚠ Must be at most {max_val}")
                continue
            return num
        except ValueError:
            print("  ⚠ Please enter a valid number")
