"""
IBM Coding Question 9: LCM of three numbers
Source: https://prepinsta.com/ibm/coding/lcm-of-three-numbers/
        (linked from https://prepinsta.com/ibm/coding/)

Problem (in my own words):
    Read three positive whole numbers and print their LCM (Least Common
    Multiple): the smallest number that all three divide with no remainder.

Sample input:   12 15 10
Sample output:  60

Idea: LCM(a, b) = a * b // HCF(a, b)
      and LCM(a, b, c) = LCM(LCM(a, b), c)
HCF is done with a loop, the same way as in q01.

Time:  O(log(max number))  - a few HCF calls
Space: O(1)
"""


def hcf(a, b):
    # Euclid's algorithm with a loop (see q01_hcf_without_recursion.py)
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a, b):
    # Product divided by the HCF gives the smallest common multiple
    return a * b // hcf(a, b)


def lcm_of_three(a, b, c):
    # First the LCM of a and b, then combine that with c
    return lcm(lcm(a, b), c)


# Run with: python3 q09_lcm_of_three_numbers.py
if __name__ == "__main__":
    assert lcm_of_three(12, 15, 10) == 60   # sample
    assert lcm_of_three(2, 3, 5) == 30      # no common factors
    assert lcm_of_three(4, 4, 4) == 4       # all the same
    assert lcm_of_three(1, 7, 14) == 14     # one divides another
    print("LCM(12, 15, 10) =", lcm_of_three(12, 15, 10))  # 60
    print("All tests passed")
