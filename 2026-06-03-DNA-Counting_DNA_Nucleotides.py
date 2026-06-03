# Problem
# A string is simply an ordered collection of symbols selected from some alphabet and formed into a word; the length of a string is the number of symbols that it contains.

# An example of a length 21 DNA string (whose alphabet contains the symbols 'A', 'C', 'G', and 'T') is "ATGCTTCAGAAAGGTCTTACG."

# Given: A DNA string s
# of length at most 1000 nt.

# Return: Four integers (separated by spaces) counting the respective number of times that the symbols 'A', 'C', 'G', and 'T' occur in s

# Sample Dataset
# AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC
# Sample Output
# 20 12 17 21

# importance:  Counting the occurrence of Adenine (A), Guanine (G), Cytosine (C), and Thymine (T) in a DNA sequence is fundamental to molecular biology. 
# It allows scientists to determine structural stability, optimize laboratory experiments like PCR, 
# and understand the evolutionary history and gene density of an organism

import sys


def count_dna_nucleotides(dna_string):
    count_A = dna_string.count('A')
    count_C = dna_string.count('C')
    count_G = dna_string.count('G')
    count_T = dna_string.count('T')
    return count_A, count_C, count_G, count_T


def main():
    if len(sys.argv) != 2:
        print('Usage: python 2026-06-03-DNA-Counting_DNA_Nucleotides.py <input_file>')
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