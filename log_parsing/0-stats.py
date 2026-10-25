#!/usr/bin/python3
"""
Reads stdin line by line and computes metrics.
"""
import sys


def print_stats(total_size, status_codes):
    """
    Prints the accumulated statistics in ascending order.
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
            tokens = line.split()

            try:
                # A valid line must have at least the required tokens
                if len(tokens) < 7:
                    continue

                # Validate the exact "GET /projects/260 HTTP/1.1" signature from the end
                if tokens[-3] != 'HTTP/1.1"' or tokens[-4] != '/projects/260' or tokens[-5] != '"GET':
                    continue

                # Extract status code and file size
                status_code = tokens[-2]
                file_size = int(tokens[-1])

                # Accumulate valid metrics
                if status_code in status_codes:
                    status_codes[status_code] += 1
                total_size += file_size
                
                # Only increment line count for successfully matched/parsed lines
                line_count += 1

            except (IndexError, ValueError):
                continue

            if line_count > 0 and line_count % 10 == 0:
                print_stats(total_size, status_codes)

        # Print final stats when stdin closes normally (EOF)
        print_stats(total_size, status_codes)

    except KeyboardInterrupt:
        print_stats(total_size, status_codes)
        raise


if __name__ == "__main__":
    main()