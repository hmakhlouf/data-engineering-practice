"""
Problem: Two Sum
Given a list of numbers and a target, return the positions (indexes)
of the two numbers that add up to the target.

Example: nums = [2, 7, 11, 15], target = 9  ->  [0, 1]  (because 2 + 7 = 9)
"""


def two_sum(nums, target):
    # Dictionary to remember numbers we've already seen: {number: index}
    seen = {}

    # Go through the list one number at a time
    for index, number in enumerate(nums):
        # The number we would need to reach the target
        needed = target - number

        # If we've already seen that number, we found the pair
        if needed in seen:
            return [seen[needed], index]

        # Otherwise, remember this number and its position
        seen[number] = index

    # No pair adds up to the target
    return []


# Simple checks you can run with: python interview-practice/two_sum.py
if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))   # expected [0, 1]
    print(two_sum([3, 2, 4], 6))        # expected [1, 2]
    print(two_sum([1, 2], 10))          # expected []
