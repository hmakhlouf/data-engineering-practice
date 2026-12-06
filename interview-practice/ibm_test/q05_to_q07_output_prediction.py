"""
IBM Coding Questions 5, 6 and 7: "What is the output?" (C++ pointer MCQs)
Source: https://prepinsta.com/ibm/coding/

These three are multiple-choice questions about C++ pointers. Python has no
pointers, so below each question is explained and then copied as closely as
Python allows, so you can run it and SEE the answer.

------------------------------------------------------------------------
Q5. int a=5, b=10, c=15;  int* arr[] = {&a, &b, &c};  cout << arr[1];
    Options: 5 / 10 / 15 / the address of b
    Answer:  the address of b.
    Why: arr holds ADDRESSES (pointers), not values. arr[1] is &b.
         To print 10 you would need *arr[1].

Q6. char arr[20]; for (i = 0; i < 10; i++) *(arr+i) = 65 + 1;
    *(arr+i) = 0; cout << arr;
    Options: ABCDEFGHIJ / AAAAAAAAAA / JJJJJJJJ / None of the above
    Answer:  None of the above (the site's key says A, which is wrong).
    Why: 65 + 1 = 66, which is the letter 'B', and the SAME value goes into
         every slot. So it prints "BBBBBBBBBB" (ten B's).
         The 0 written after the loop ends the C string.

Q7. char Str[] = "abcdefg"; char* ptr = Str; ptr += 5; cout << ptr;
    Options: fg / cdef / defg / abcd
    Answer:  fg
    Why: ptr starts at index 0 ('a'). Moving it 5 places lands on index 5
         ('f'), and printing a char pointer prints from there to the end.
------------------------------------------------------------------------
"""


def q5():
    a, b, c = 5, 10, 15
    # In Python, id() is the closest thing to "the address of a variable"
    arr = [id(a), id(b), id(c)]
    # arr[1] is the "address" of b, not the value 10
    return arr[1] == id(b)


def q6():
    arr = []
    for i in range(10):
        # chr(66) turns the number 66 into the letter 'B'
        arr.append(chr(65 + 1))
    return "".join(arr)


def q7():
    text = "abcdefg"
    ptr = 0          # "pointer" = an index into the string
    ptr += 5         # move forward 5 characters
    # Printing from the pointer to the end of the string
    return text[ptr:]


# Run with: python3 q05_to_q07_output_prediction.py
if __name__ == "__main__":
    assert q5() is True
    assert q6() == "BBBBBBBBBB"
    assert q7() == "fg"
    print("Q5: arr[1] is the address of b ->", q5())
    print("Q6:", q6())   # BBBBBBBBBB  -> "None of the above"
    print("Q7:", q7())   # fg
    print("All tests passed")
