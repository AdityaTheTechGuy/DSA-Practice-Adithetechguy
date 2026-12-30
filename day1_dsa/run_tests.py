"""Run the Day 1 DSA example tests."""

import time

import solutions


def build_test_cases():
    large_token_input = "repeat " * 20_000 + "unique"
    crlf_input = "go\r\nml go ai ml py"
    whitespace_only_input = " \t\r\n "

    return [
        (
            "Valid Palindrome After One Skip: abca",
            solutions.valid_palindrome_after_one_skip,
            ("abca",),
            True,
        ),
        (
            "Valid Palindrome After One Skip: abc",
            solutions.valid_palindrome_after_one_skip,
            ("abc",),
            False,
        ),
        (
            "Valid Palindrome After One Skip: a",
            solutions.valid_palindrome_after_one_skip,
            ("a",),
            True,
        ),
        (
            "Valid Palindrome After One Skip: deeee",
            solutions.valid_palindrome_after_one_skip,
            ("deeee",),
            True,
        ),
        (
            "First Non-Repeating Token: sample",
            solutions.first_non_repeating_token,
            ("go ml go ai ml py",),
            "ai",
        ),
        (
            "First Non-Repeating Token: no unique token",
            solutions.first_non_repeating_token,
            ("a a",),
            "NONE",
        ),
        (
            "First Non-Repeating Token: empty",
            solutions.first_non_repeating_token,
            ("",),
            "NONE",
        ),
        (
            "First Non-Repeating Token: CRLF",
            solutions.first_non_repeating_token,
            (crlf_input,),
            "ai",
        ),
        (
            "First Non-Repeating Token: whitespace only",
            solutions.first_non_repeating_token,
            (whitespace_only_input,),
            "NONE",
        ),
        (
            "First Non-Repeating Token: large input",
            solutions.first_non_repeating_token,
            (large_token_input,),
            "unique",
        ),
        (
            "Longest Substring At Most K Distinct: eceba",
            solutions.longest_substring_at_most_k_distinct,
            ("eceba", 2),
            3,
        ),
        (
            "Longest Substring At Most K Distinct: aa",
            solutions.longest_substring_at_most_k_distinct,
            ("aa", 1),
            2,
        ),
        (
            "Longest Substring At Most K Distinct: empty",
            solutions.longest_substring_at_most_k_distinct,
            ("", 2),
            0,
        ),
        (
            "Ship Within Days: first example",
            solutions.ship_within_days,
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5),
            15,
        ),
        (
            "Ship Within Days: second example",
            solutions.ship_within_days,
            ([3, 2, 2, 4, 1, 4], 3),
            6,
        ),
    ]


def main() -> int:
    passed = 0
    failed = 0

    for name, function, args, expected in build_test_cases():
        started = time.perf_counter()
        try:
            actual = function(*args)
        except Exception as error:
            elapsed_ms = (time.perf_counter() - started) * 1_000
            print(
                f"FAIL | {name} | {type(error).__name__}: {error} | {elapsed_ms:.3f} ms"
            )
            failed += 1
            continue

        elapsed_ms = (time.perf_counter() - started) * 1_000
        if actual == expected:
            print(f"PASS | {name} | {elapsed_ms:.3f} ms")
            passed += 1
        else:
            print(
                f"FAIL | {name} | expected {expected!r}, got {actual!r} "
                f"| {elapsed_ms:.3f} ms"
            )
            failed += 1

    print(f"\nResults: {passed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
