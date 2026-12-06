#!/usr/bin/python3
"""
Module for validating UTF-8 encoding.
"""


def validUTF8(data):
    """
    Determines if a given data set represents a valid UTF-8 encoding.

    Args:
        data (list of int): List of integers representing bytes of data.

    Returns:
        bool: True if data is a valid UTF-8 encoding, else False.
    """
    remaining_bytes = 0

    for num in data:
        # Keep only the 8 least significant bits
        byte = num & 0xFF

        if remaining_bytes == 0:
            # Count leading 1s to determine the byte length of the character
            mask = 0x80
            while mask & byte:
                remaining_bytes += 1
                mask >>= 1

            # 1-byte character (starts with 0)
            if remaining_bytes == 0:
                continue

            # UTF-8 characters can only be 2 to 4 bytes long
            if remaining_bytes == 1 or remaining_bytes > 4:
                return False

            # Subtract the leading byte itself
            remaining_bytes -= 1
        else:
            # Continuation bytes must start with '10' (0b10xxxxxx)
            if not (byte & 0x80 and not (byte & 0x40)):
                return False
            remaining_bytes -= 1

    return remaining_bytes == 0
