"""Your implementations for the Day 1 DSA problems."""

import sys


def valid_palindrome_after_one_skip(s: str) -> bool:
    def is_palindrome_range(i: int, j: int) -> bool:
        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True

    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return is_palindrome_range(left + 1, right) or is_palindrome_range(
                left, right - 1
            )
        left += 1
        right -= 1
    return True

    raise NotImplementedError("Implement valid_palindrome_after_one_skip")


def first_non_repeating_token(data: str) -> str:
    """Return the first unique whitespace-separated token, or 'NONE'."""

    for i in range(len(data)):
        if data[i].isspace():
            continue
        token_start = i
        while i < len(data) and not data[i].isspace():
            i += 1
        token = data[token_start:i]
        if data.count(token) == 1:
            return token

    return "NONE"

    raise NotImplementedError("Implement first_non_repeating_token")


def longest_substring_at_most_k_distinct(s: str, k: int) -> int:

    left = 0
    right = 0
    freq = {}
    max_length = 0

    while right < len(s):
        freq[s[right]] = freq.get(s[right], 0) + 1

        while len(freq) > k:
            freq[s[left]] -= 1
            if freq[s[left]] == 0:
                del freq[s[left]]
            left += 1
        right += 1
        max_length = max(max_length, right - left)

    return max_length

    raise NotImplementedError("Implement longest_substring_at_most_k_distinct")


def ship_within_days(weights: list[int], days: int) -> int:
    def can_ship(capacity: int) -> bool:
        current_weight = 0
        required_days = 1

        for weight in weights:
            if current_weight + weight > capacity:
                required_days += 1
                current_weight = 0
            current_weight += weight

        return required_days <= days

    lo = max(weights)
    hi = sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        if can_ship(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo

    raise NotImplementedError("Implement ship_within_days")


if __name__ == "__main__":
    print(first_non_repeating_token(sys.stdin.read()))
