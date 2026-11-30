# Rosalind Bioinformatics Problems 01–10

Ten Python solutions demonstrating sequence manipulation, FASTA parsing, recurrence relations, Mendelian probability, and position-based sequence analysis.

I implemented these solutions using Python's standard library. The [notebook](problems_01_to_10.ipynb) presents each approach alongside its code and saved output. Inputs are numbered to match their problem sections and stored once in [data/](data/).

## Problems and skills

| Problem | Rosalind ID | Topic | Approach |
| --- | --- | --- | --- |
| 01 | DNA | Nucleotide composition | Count A, C, G, and T |
| 02 | RNA | DNA transcription | Replace T with U |
| 03 | REVC | Reverse complement | Reverse traversal and base mapping |
| 04 | FIB | Population recurrence | Iterative recurrence calculation |
| 05 | GC | FASTA and GC content | Parse records and compare GC percentages |
| 06 | HAMM | Hamming distance | Compare equal-length sequences |
| 07 | IPRB | Mendelian inheritance | Calculate offspring probabilities |
| 08 | PROT | RNA translation | Map codons and stop at a termination codon |
| 09 | SUBS | Motif search | Find overlapping matches with 1-based positions |
| 10 | CONS | Consensus and profile | Build position-specific nucleotide counts |

## Organization

- `problems_01_to_10.ipynb` contains the ten problem sections, approaches, outputs, and completion record.
- `problem_01_dna.py` and `problem_02_rna.py` provide reusable functions and command-line entry points for the first two problems. The notebook calls these implementations.
- `data/problem_01_dna.txt` through `data/problem_10_cons.txt` contain the corresponding inputs.

## Run

Use Python 3. Start Jupyter from the repository root and run the notebook cells in order.

```bash
git clone https://github.com/jennyfzhao/rosalind-python-solutions.git
cd rosalind-python-solutions
python -m pip install notebook
jupyter notebook problems_01_to_10.ipynb
```

The first two solutions also run from the command line.

```bash
python problem_01_dna.py data/problem_01_dna.txt
python problem_02_rna.py data/problem_02_rna.txt
```

All ten notebook solutions were executed against the included datasets and matched the uploaded output records. The solutions assume the input formats specified by their Rosalind problem statements, including equal-length strings for Hamming distance and aligned FASTA sequences for the consensus problem.

Problem statements and datasets are from [Rosalind](https://rosalind.info/).
