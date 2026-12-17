#!/usr/bin/env python3
"""Encryption I: Caesar Cipher

To run regression tests:

python3 -m doctest bb_e1cc.py"""

def entry_point(string: str, rotation: int) -> str:
    """Runs the cipher. `string` is the original text. `rotation` is the left shift value.
    
    >>> entry_point("MEDIA FLASH LOGIC CLOUD ENTER", 23)
    PHGLD IODVK ORJLF FORXG HQWHU
    
    >>> entry_point(2, 3)
    3
    """
    return_string = ""
    string = string.upper()
    for character in [*string]:
        char_code = int(ord(character) - rotation)
        if char_code < 65:
            char_code += 26
        if char_code == 48 or char_code == 35:
            char_code = 32
        return_string += chr(char_code)
    print(f"{return_string}")


def main():
    """Main entry point"""
    string = input("String to rotate: ")
    rotation = int(input("How many rotations: "))
    entry_point(string, rotation)


if __name__ == "__main__":
    main()
