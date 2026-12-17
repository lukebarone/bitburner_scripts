#!/usr/bin/env python3
"""Encryption II: Vegenere Cipher

To run regression tests:

python3 -m doctest bb_e2vc.py"""

def entry_point(plain_text: str, keyword: str) -> str:
    """First string takes the plain text; second string takes the keyword. Assume all is ASCII.
    
    >>> entry_point("DASHBOARD", "LINUX")
    OIFBYZIEX
    
    >>> entry_point("TABLEARRAYENTERCACHEMEDIA", "MONITOR")
    FOOTXOIDOLMGHVDQNKASDQRVI
    """
    return_string = ""
    string = plain_text.upper()
    keyword_index = 0
    for character in [*string]:
        if keyword_index == len([*keyword]):
            keyword_index = 0
        char_code = int(ord(character) + ord(keyword[keyword_index]) - 65)
        if char_code < 65:
            char_code += 26
        if char_code > 90:
            char_code -= 26
        return_string += chr(char_code)
        keyword_index += 1
    print(f"{return_string}")
    return return_string.upper()


def main():
    """ Main entry point"""
    string = input("Plain text string: ")
    keyword = input("Keyword: ")
    entry_point(string, keyword)


if __name__ == "__main__":
    main()
