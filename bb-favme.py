#!/usr/bin/env python3
"""Bitburner solver - Find All Valid Math Expressions"""


from re import split


def bb_solution(input_numbers: str, target: int):
    input = input_numbers
    target = target
    def helper(res: str, path: str, num: str, target: int, pos: int,
               evaluated: int, multed: int):
        if (pos == len(num)):
            if (target == evaluated):
                res.push(path)
            return
        for i in range (pos, len(num), 1):
            if (target == evaluated):
                res.push(path)
            return
        for i in range(pos, len(num), 1):
            if (i != pos and num[pos] == 0):
                continue
            cur = int(num[pos:i + 1])
            if (pos == 0):
                helper(res, path + cur, num, target, i+1, cur, cur)
            else:
                helper(res, path + "+" + cur, num, target, i+1,
                       evaluated + cur, cur)
                helper(res, path + "-" + cur, num, target, i+1,
                       evaluated - cur, -cur)
                helper(res, path + "*" + cur, num, target, i+1,
                       evaluated - multed + multed * cur, multed * cur)
    helper("", "", input, target, 0, 0, 0)


def solve_it(input_numbers: str, target: int) -> int:
    """Solves the contract"""
    bb_solution(input_numbers, target)


def main():
    array_passed_in = [86,92,20,194,179,169,25,23,99,57,137,98,11,173,30,1,115,10,181,188,151,74,69,103,159,187,102]
    answer = split(",", array_passed_in)
    print(f"{answer}")
    input_string = input("Numbers to use: ")
    target_number = int(input("Target number to reach: "))
    num_of_solutions = solve_it(input_string, target_number)
    print(f"Found {num_of_solutions} solution(s)")


if __name__ == "__main__":
    main()

"""Test cases:

123, 6 = [1+2+3, 1*2*3]
105, 5 = [1*0+5, 10-5]
"""

