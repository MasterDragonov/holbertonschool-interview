#!/usr/bin/python3
"""
Reads stdin line by line and computes metrics.
"""
import sys


def print_stats(total_size, status_codes):
    """
    Prints the accumulated statistics.
    """
    print("File size: {}".format(total_size))
    for code in sorted(status_codes.keys()):
        if status_codes[code] > 0:
            print("{}: {}".format(code, status_codes[code]))


def main():
    """
    Main processing loop.
    """
    total_size = 0
    status_codes = {
        "200": 0, "301": 0, "400": 0, "401": 0,
        "403": 0, "404": 0, "405": 0, "500": 0
    }
    line_count = 0

    try:
        for line in sys.stdin:
            line_count += 1
            tokens = line.split()

            try:
                if len(tokens) < 7:
                    continue

                file_size = int(tokens[-1])
                status_code = tokens[-2]

                if tokens[-3] != '"HTTP/1.1"' or tokens[-4] != '/projects/260' or tokens[-5] != '"GET':
                    continue

                if status_code in status_codes:
                    status_codes[status_code] += 1
                total_size += file_size

            except (IndexError, ValueError):
                continue

            if line_count % 10 == 0:
                print_stats(total_size, status_codes)

        print_stats(total_size, status_codes)

    except KeyboardInterrupt:
        print_stats(total_size, status_codes)
        raise


if __name__ == "__main__":
    main()
