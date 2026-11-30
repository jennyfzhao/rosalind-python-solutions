# Rosalind Python Solutions

Python solutions to ten introductory bioinformatics problems from [Rosalind](https://rosalind.info/), covering sequence processing, recurrence relations, probability, and sequence profiles.

## Solutions

| Problem | Implementation |
| --- | --- |
| DNA — Counting DNA Nucleotides | Python script, reused in the notebook |
| RNA — Transcribing DNA into RNA | Python script, reused in the notebook |
| REVC — Complementing a Strand of DNA | Notebook |
| FIB — Rabbits and Recurrence Relations | Notebook |
| GC — Computing GC Content | Notebook |
| HAMM — Counting Point Mutations | Notebook |
| IPRB — Mendel's First Law | Notebook |
| PROT — Translating RNA into Protein | Notebook |
| SUBS — Finding a Motif in DNA | Notebook |
| CONS — Consensus and Profile | Notebook |

Open [the solutions notebook](rosalind_extra_credit_jennyfz.ipynb) for the code, saved outputs, and Rosalind completion screenshot. Each input file is stored once in [data/](data/). The notebook reuses the existing DNA and RNA functions to avoid duplicate implementations.

## Run

Start Jupyter from the repository root and run the notebook cells in order. The solutions use Python's standard library.

```bash
python -m pip install notebook
jupyter notebook rosalind_extra_credit_jennyfz.ipynb
```

The original DNA and RNA scripts also accept an input filename.

```bash
python 2026-06-03-DNA-Counting_DNA_Nucleotides.py data/rosalind_dna.txt
python 2026-06-03-RNA-Transcribing_DNA_to_RNA.py data/rosalind_rna.txt
```
