"""Rosalind DNA: Counting DNA Nucleotides."""

import sys


def count_dna_nucleotides(dna_string):
    count_A = dna_string.count('A')
    count_C = dna_string.count('C')
    count_G = dna_string.count('G')
    count_T = dna_string.count('T')
    return count_A, count_C, count_G, count_T

def main():
    if len(sys.argv) != 2:
        print('Usage: python problem_01_dna.py <input_file>')
        sys.exit(1)

    input_path = sys.argv[1]

    try:
        with open(input_path, 'r') as file:
            dna_string = file.read().strip()
    except FileNotFoundError:
        print(f'Error: file not found: {input_path}', file=sys.stderr)
        sys.exit(1)
    except IOError as exc:
        print(f'Error reading file: {exc}', file=sys.stderr)
        sys.exit(1)

    a, c, g, t = count_dna_nucleotides(dna_string)
    print(a, c, g, t)


if __name__ == '__main__':
    main()