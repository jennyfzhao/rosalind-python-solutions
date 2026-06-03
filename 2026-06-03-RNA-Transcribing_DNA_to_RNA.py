# Problem
# An RNA string is a string formed from the alphabet containing 'A', 'C', 'G', and 'U'.

# Given a DNA string t
# corresponding to a coding strand, its transcribed RNA string u
# is formed by replacing all occurrences of 'T' in t
# with 'U' in u
#.

# Given: A DNA string t
# having length at most 1000 nt.

# Return: The transcribed RNA string of t

# Sample Dataset
# GATGGAACTTGACTACGTAAATT
# Sample Output
# GAUGGAACUUGACUACGUAAAUU

import sys

def transcribe_dna_to_rna(dna_string):
    rna_string = dna_string.replace('T', 'U')
    return rna_string

def main():
    if len(sys.argv) != 2:
        print('Usage: python 2026-06-03-RNA-Transcribing_DNA_to_RNA.py <input_file>')
        sys.exit(1)

    input_file = sys.argv[1]

    with open(input_file, 'r') as f:
        dna_string = f.read().strip()

    rna_string = transcribe_dna_to_rna(dna_string)

    print(rna_string)
if __name__ == '__main__':
    main()