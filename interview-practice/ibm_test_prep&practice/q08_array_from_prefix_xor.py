"""
IBM Coding Question 8: Find the original array from its prefix XOR
Source: https://prepinsta.com/ibm/coding/

Problem (in my own words):
    There is a hidden array `arr` of non-negative whole numbers.
    You are given `pref`, where
        pref[i] = arr[0] XOR arr[1] XOR ... XOR arr[i]
    (XOR, written ^ in Python, compares bits: 1 if they differ, 0 if same.)
    Rebuild `arr`. There is always exactly one answer.

Sample input:   pref = [3, 5, 2, 10]
Sample output:  [3, 6, 7, 8]

Note: the site prints "3 8 10 2", which is wrong: 3 ^ 8 = 11, not 5.
Check of the answer above: 3 = 3, 3^6 = 5, 5^7 = 2, 2^8 = 10. Correct.

Idea: XOR undoes itself (x ^ y ^ y == x). Since
    pref[i] = pref[i-1] ^ arr[i]
we get
    arr[i] = pref[i-1] ^ pref[i]

Time:  O(n)  - one pass
Space: O(n)  - the answer list
"""


def find_array(pref):
    # Empty input -> empty answer
    if not pref:
        return []

    # The first element is the same in both lists
    arr = [pref[0]]

    # Every other element: XOR two neighbours of pref
    for i in range(1, len(pref)):
        arr.append(pref[i - 1] ^ pref[i])
    return arr


def prefix_xor(arr):
    # Helper used only for testing: rebuild pref from arr
    result, running = [], 0
    for x in arr:
        running ^= x
        result.append(running)
    return result


# Run with: python3 q08_array_from_prefix_xor.py
if __name__ == "__main__":
    assert find_array([3, 5, 2, 10]) == [3, 6, 7, 8]   # sample
    assert find_array([13]) == [13]                    # single element
    assert find_array([]) == []                        # empty
    # Round trip: arr -> pref -> arr should give back the same list
    original = [5, 2, 0, 3, 1]
    assert find_array(prefix_xor(original)) == original
    print("Original Array:", find_array([3, 5, 2, 10]))  # [3, 6, 7, 8]
    print("All tests passed")
