"""Rosalind RNA: Transcribing DNA into RNA."""

import sys

def transcribe_dna_to_rna(dna_string):
    rna_string = dna_string.replace('T', 'U')
    return rna_string

def main():
    if len(sys.argv) != 2:
        print('Usage: python problem_02_rna.py <input_file>')
        sys.exit(1)

    input_file = sys.argv[1]

    with open(input_file, 'r') as f:
        dna_string = f.read().strip()

    rna_string = transcribe_dna_to_rna(dna_string)

    print(rna_string)
if __name__ == '__main__':
    main()