"""
IBM Coding Question 3: Convert a decimal number to binary
Source: https://prepinsta.com/ibm/coding/

Problem (in my own words):
    Read a whole number (base 10) and print it in binary (base 2).
    The site shows this in C++; here it is in Python.
    The site gives no sample, so these are my own examples:

Sample input:   10
Sample output:  1010

Idea: divide by 2 again and again. Each remainder (0 or 1) is one binary
digit, starting from the RIGHT end, so we reverse them at the end.
(In real code you could just use bin(n)[2:], but interviews usually want
to see the loop.)

Time:  O(log n)  - one step per binary digit
Space: O(log n)  - the list of digits
"""


def to_binary(n):
    # Special case: 0 is just "0"
    if n == 0:
        return "0"

    digits = []
    while n > 0:
        # The remainder after dividing by 2 is the next binary digit
        digits.append(str(n % 2))
        # Move on to the rest of the number
        n = n // 2

    # Digits were collected right-to-left, so reverse them
    return "".join(reversed(digits))


# Run with: python3 q03_decimal_to_binary.py
if __name__ == "__main__":
    assert to_binary(10) == "1010"
    assert to_binary(0) == "0"
    assert to_binary(1) == "1"
    assert to_binary(255) == "11111111"
    # Compare against Python's built-in for many numbers
    for n in range(200):
        assert to_binary(n) == bin(n)[2:]
    print("Binary of the given number =", to_binary(10))  # 1010
    print("All tests passed")
