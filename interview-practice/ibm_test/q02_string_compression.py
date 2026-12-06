"""
IBM Coding Question 2: Proper compression of a string
Source: https://prepinsta.com/ibm/coding/

Problem (in my own words):
    You get a "badly" compressed string: each letter is followed by a count,
    but the same letter can appear more than once, e.g. "a3b5c2a2".
    Return the PROPER compression: each letter only once, letters in
    alphabetical order, each followed by its TOTAL count.

Sample input:   a3b5c2a2
Sample output:  a5b5c2      (a = 3 + 2, b = 5, c = 2)

Note: the site's own code comment shows "aaabbbbbcc", which does not match
its own rule. The output above follows the rule in the statement.
This solution also handles counts with more than one digit, e.g. "a12".

Time:  O(n + k log k)  - read the string once, then sort k distinct letters
Space: O(k)            - one dictionary entry per distinct letter
"""


def compress(s):
    totals = {}   # {letter: total count}
    i = 0

    # Walk through the string one "letter + number" block at a time
    while i < len(s):
        letter = s[i]
        i += 1

        # Read all the digits after the letter (the count can be 2+ digits)
        number = ""
        while i < len(s) and s[i].isdigit():
            number += s[i]
            i += 1

        # Add this count to the letter's running total
        totals[letter] = totals.get(letter, 0) + int(number)

    # Build the answer: letters in alphabetical order, each with its total
    result = ""
    for letter in sorted(totals):
        result += letter + str(totals[letter])
    return result


# Run with: python3 q02_string_compression.py
if __name__ == "__main__":
    assert compress("a3b5c2a2") == "a5b5c2"     # sample from the question
    assert compress("c1b2a3") == "a3b2c1"       # needs sorting
    assert compress("a12a3") == "a15"           # multi-digit counts
    assert compress("z1") == "z1"               # single block
    print(compress("a3b5c2a2"))  # a5b5c2
    print("All tests passed")
