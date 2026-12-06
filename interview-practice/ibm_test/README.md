# IBM coding assessment practice (Python)

Questions from [PrepInsta's IBM coding page](https://prepinsta.com/ibm/coding/),
rewritten in my own words and solved in simple Python. Each file has the
problem, a sample, a commented solution, time/space complexity and tests.

## How to use

Run any file with `python3 <file>`; it prints `All tests passed` when it works.

| # | File | Question | Topic |
|---|------|----------|-------|
| 1 | [q01_hcf_without_recursion.py](q01_hcf_without_recursion.py) | HCF of two numbers without recursion | Math, loops |
| 2 | [q02_string_compression.py](q02_string_compression.py) | Proper compression of a string (`a3b5c2a2` -> `a5b5c2`) | Strings, dictionaries |
| 3 | [q03_decimal_to_binary.py](q03_decimal_to_binary.py) | Decimal to binary | Math, loops |
| 4 | [q04_fibonacci_triangle.py](q04_fibonacci_triangle.py) | Fibonacci triangle | Loops, patterns |
| 5-7 | [q05_to_q07_output_prediction.py](q05_to_q07_output_prediction.py) | C++ "what is the output?" pointer questions, explained and shown in Python | Pointers / indexing |
| 8 | [q08_array_from_prefix_xor.py](q08_array_from_prefix_xor.py) | Original array from prefix XOR | Arrays, bit operations |
| 9 | [q09_lcm_of_three_numbers.py](q09_lcm_of_three_numbers.py) | LCM of three numbers (linked from the page) | Math |

## Notes on the source page

- Q2: the site's code comment shows `aaabbbbbcc`, which contradicts its own rule; the correct output is `a5b5c2`.
- Q6: the site's answer key says `ABCDEFGHIJ`, but the code prints `BBBBBBBBBB`, so the answer is "None of the above".
- Q8: the site's sample output `3 8 10 2` is wrong; the correct answer is `3 6 7 8`.
- Q3 and Q4 have no sample on the site, so the examples are my own.
- The page also links "GCD of two numbers", which is the same problem as Q1.
