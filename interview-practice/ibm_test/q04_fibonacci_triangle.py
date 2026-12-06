"""
IBM Coding Question 4: Fibonacci triangle
Source: https://prepinsta.com/ibm/coding/

Problem (in my own words):
    Read a limit n and print n rows. Row i (starting at 1) holds the
    first i numbers of the Fibonacci series 1, 1, 2, 3, 5, 8, ...
    (each number is the sum of the two before it).
    The site shows only C++ code with no sample, so this is my own example:

Sample input:   5
Sample output:
    1
    1 1
    1 1 2
    1 1 2 3
    1 1 2 3 5

Time:  O(n^2)  - row i prints i numbers
Space: O(n)    - the longest row
"""


def fibonacci_row(length):
    # Build the first `length` Fibonacci numbers: 1, 1, 2, 3, 5, ...
    row = []
    a, b = 1, 1
    for _ in range(length):
        row.append(a)
        # Next pair: b becomes the current, a + b the one after it
        a, b = b, a + b
    return row


def fibonacci_triangle(n):
    # Row 1 has 1 number, row 2 has 2 numbers, ... row n has n numbers
    return [fibonacci_row(i) for i in range(1, n + 1)]


# Run with: python3 q04_fibonacci_triangle.py
if __name__ == "__main__":
    triangle = fibonacci_triangle(5)
    assert triangle[0] == [1]
    assert triangle[1] == [1, 1]
    assert triangle[4] == [1, 1, 2, 3, 5]
    assert fibonacci_triangle(0) == []
    for row in triangle:
        # Print the numbers of the row separated by spaces
        print(" ".join(str(x) for x in row))
    print("All tests passed")
