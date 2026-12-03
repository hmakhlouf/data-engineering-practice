"""
IBM Coding Question 1: HCF (GCD) of two numbers, without recursion
Source: https://prepinsta.com/ibm/coding/

Problem (in my own words):
    You get two positive whole numbers on one line, separated by a space.
    Print their HCF (Highest Common Factor, also called GCD): the biggest
    number that divides both of them with no remainder.
    You must NOT use recursion (a function calling itself).

Sample input:   70 15
Sample output:  5

Idea: Euclid's algorithm, written with a while loop.
    HCF(a, b) == HCF(b, a % b), and HCF(a, 0) == a.

Time:  O(log(min(a, b)))  - the numbers shrink fast on each step
Space: O(1)               - only two variables
"""


def hcf(a, b):
    # Keep going until the second number becomes 0
    while b != 0:
        # Replace (a, b) with (b, remainder of a / b)
        a, b = b, a % b
    # When b is 0, a holds the answer
    return a


# Run with: python3 q01_hcf_without_recursion.py
if __name__ == "__main__":
    assert hcf(70, 15) == 5      # sample from the question
    assert hcf(15, 70) == 5      # order does not matter
    assert hcf(17, 5) == 1       # no common factor except 1
    assert hcf(12, 12) == 12     # same number twice
    assert hcf(100, 25) == 25    # one divides the other
    print("HCF of 70 and 15 =", hcf(70, 15))  # 5
    print("All tests passed")
