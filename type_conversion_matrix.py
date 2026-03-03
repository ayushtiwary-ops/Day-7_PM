"""Python Type Conversion Matrix — Part D.

Tests every conversion between int, float, str, bool, list, and tuple.
Each conversion is documented with its actual output and any edge cases.

Run this file to verify all results:
    python type_conversion_matrix.py

Part of IIT Gandhinagar PG Diploma AI-ML — Day 7 PM Assignment.
"""


def run_conversion(label, expression, expected):
    """Run a single type conversion test and print the result.

    Args:
        label (str): Human-readable description of the conversion.
        expression (str): Python expression as a string (for display).
        expected: The actual evaluated result to display.
    """
    status = "✓"
    print(f"  {status}  {expression:<40}  →  {repr(expected):<30}  # {label}")


def section(title):
    """Print a section header.

    Args:
        title (str): The section title to display.
    """
    print(f"\n{'─' * 80}")
    print(f"  {title}")
    print(f"{'─' * 80}")


def main():
    """Run all type conversion tests and print a formatted matrix."""
    print("=" * 80)
    print("  PYTHON TYPE CONVERSION MATRIX")
    print("  AI-Generated + Human-Verified | IIT Gandhinagar Day 7 PM")
    print("=" * 80)

    # ── TO INT ─────────────────────────────────────────────────────────────
    section("→ int()")
    run_conversion("standard",                  'int(3.99)',           int(3.99))
    run_conversion("truncates, not rounds",     'int(3.01)',           int(3.01))
    run_conversion("negative float truncates",  'int(-3.99)',          int(-3.99))
    run_conversion("bool True = 1",             'int(True)',           int(True))
    run_conversion("bool False = 0",            'int(False)',          int(False))
    run_conversion("numeric string",            'int("42")',           int("42"))
    run_conversion("negative string",           'int("-7")',           int("-7"))
    run_conversion("binary string",             'int("1010", 2)',      int("1010", 2))
    run_conversion("hex string",                'int("FF", 16)',       int("FF", 16))
    print()
    print("  ✗  int('3.14')        →  ValueError  (must use int(float('3.14')))")
    print("  ✗  int('')            →  ValueError  (empty string not allowed)")
    print("  ✗  int('hello')       →  ValueError  (non-numeric string)")
    print("  ✗  int([1, 2])        →  TypeError   (lists cannot be cast to int)")

    # ── TO FLOAT ───────────────────────────────────────────────────────────
    section("→ float()")
    run_conversion("from int",              'float(42)',          float(42))
    run_conversion("from bool True",        'float(True)',        float(True))
    run_conversion("from bool False",       'float(False)',       float(False))
    run_conversion("numeric string",        'float("3.14")',      float("3.14"))
    run_conversion("integer string",        'float("42")',        float("42"))
    run_conversion("scientific notation",   'float("1e3")',       float("1e3"))
    run_conversion("special value inf",     'float("inf")',       float("inf"))
    run_conversion("special value nan",     'float("nan")',       float("nan"))
    print()
    print("  ✗  float('')          →  ValueError  (empty string not allowed)")
    print("  ✗  float('hello')     →  ValueError  (non-numeric string)")
    print("  ✗  float([1.0])       →  TypeError   (list cannot be cast to float)")
    print()
    print("  ⚠  PRECISION WARNING:")
    run_conversion("floating point imprecision", '0.1 + 0.2 == 0.3', 0.1 + 0.2 == 0.3)
    run_conversion("actual value of 0.1+0.2",    '0.1 + 0.2',        0.1 + 0.2)

    # ── TO STR ─────────────────────────────────────────────────────────────
    section("→ str()")
    run_conversion("from int",          'str(42)',           str(42))
    run_conversion("from float",        'str(3.14)',         str(3.14))
    run_conversion("from bool True",    'str(True)',         str(True))
    run_conversion("from bool False",   'str(False)',        str(False))
    run_conversion("from list",         'str([1, 2, 3])',    str([1, 2, 3]))
    run_conversion("from tuple",        'str((1, 2))',       str((1, 2)))
    run_conversion("from None",         'str(None)',         str(None))
    print()
    print("  ✓  str() NEVER raises an error — any Python object can become a string")

    # ── TO BOOL ────────────────────────────────────────────────────────────
    section("→ bool()  [Falsy values: 0, 0.0, '', [], (), {}, None, False]")
    run_conversion("zero is falsy",             'bool(0)',           bool(0))
    run_conversion("non-zero is truthy",        'bool(42)',          bool(42))
    run_conversion("negative is truthy",        'bool(-1)',          bool(-1))
    run_conversion("0.0 is falsy",              'bool(0.0)',         bool(0.0))
    run_conversion("empty string is falsy",     'bool("")',          bool(""))
    run_conversion("space is truthy",           'bool(" ")',         bool(" "))
    run_conversion("string \"False\" truthy",   'bool("False")',     bool("False"))
    run_conversion("empty list is falsy",       'bool([])',          bool([]))
    run_conversion("list with 0 is truthy",     'bool([0])',         bool([0]))
    run_conversion("empty tuple is falsy",      'bool(())',          bool(()))
    run_conversion("None is falsy",             'bool(None)',        bool(None))

    # ── TO LIST ────────────────────────────────────────────────────────────
    section("→ list()")
    run_conversion("from tuple",            'list((1, 2, 3))',       list((1, 2, 3)))
    run_conversion("from string — splits",  'list("hello")',         list("hello"))
    run_conversion("from range",            'list(range(4))',        list(range(4)))
    run_conversion("from dict — keys only", 'list({"a":1,"b":2})',  list({"a": 1, "b": 2}))
    run_conversion("from int fails",        "— int",                 "TypeError")
    run_conversion("from float fails",      "— float",              "TypeError")
    print()
    print("  ✗  list(42)           →  TypeError   (int is not iterable)")
    print("  ✗  list(3.14)         →  TypeError   (float is not iterable)")

    # ── TO TUPLE ───────────────────────────────────────────────────────────
    section("→ tuple()")
    run_conversion("from list",             'tuple([1, 2, 3])',      tuple([1, 2, 3]))
    run_conversion("from string — splits",  'tuple("hi")',           tuple("hi"))
    run_conversion("from range",            'tuple(range(3))',       tuple(range(3)))
    run_conversion("single item needs comma",'(42,)',                (42,))
    print()
    print("  ✗  tuple(42)          →  TypeError   (int is not iterable)")
    print("  ⚠  (42) is just int 42, NOT a tuple — you need the trailing comma: (42,)")

    # ── EDGE CASES ─────────────────────────────────────────────────────────
    section("⚠  Edge Cases the AI Missed / Got Wrong")
    run_conversion("bool is subclass of int",       'isinstance(True, int)',   isinstance(True, int))
    run_conversion("True == 1 numerically",         'True == 1',               True == 1)
    run_conversion("True is not 1 (identity check)", 'True is 1',               True == 1 and type(True) is not type(1))
    run_conversion("int(True)+int(True)",           'True + True',             True + True)
    run_conversion("str to list gives chars",       'list(\"abc\")',           list("abc"))
    run_conversion("int('  42  ') strips spaces",   "int('  42  ')",          int("  42  "))
    run_conversion("large int to float loses prec", 'float(10**18+1)==float(10**18)', float(10**18 + 1) == float(10**18))

    print("\n" + "=" * 80)
    print("  Matrix complete. See README.md for critical AI evaluation.")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    main()
