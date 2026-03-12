# RNA Sequence Simulator

## Overview

This project is a command-line **RNA sequence simulator** written in Python.
The program generates synthetic RNA sequences in **FASTA format** and allows the user to control different parameters such as sequence length, probability of complete ORFs, and the addition of flanking regions.

The goal of this project is to practice:

* writing modular Python code
* organizing a project structure
* using command-line arguments
* generating biological sequence data
* producing properly formatted FASTA files

The simulator can generate both **complete open reading frames (ORFs)** and **partial sequences**, optionally with **flanking regions**, and calculates useful metadata such as GC content and ambiguity content.

---

# Project Structure

```
rna-simulator/
├── README.md
├── LICENSE
├── pseudocode.txt
├── environment.yml
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── simulator.py
│   └── sequence_lib.py
└── examples/
    ├── example_output.fasta
    └── example_run.txt
```

### Description of Files

**README.md**
Project description and instructions.

**pseudocode.txt**
High-level algorithm describing the program logic.

**environment.yml**
Conda environment specification.

**src/main.py**
Entry point of the program. Handles command-line arguments and runs the simulator.

**src/simulator.py**
Contains the `Simulator` class responsible for generating RNA sequences.

**src/sequence_lib.py**
Utility functions for sequence analysis and generation.

**examples/**
Example outputs showing how the simulator works.

---

# Installation

This project uses **Python and Conda**.

### 1. Clone the repository

```bash
git clone <repository-url>
cd rna-simulator
```

### 2. Create the conda environment

```bash
conda env create -f environment.yml
```

### 3. Activate the environment

```bash
conda activate rna-simulator-env
```

---

# How to Run the Simulator

Run the program from the **src directory**:

```bash
python main.py
```

This will generate **10 RNA sequences** by default and save them to:

```
sequences.fasta
```

---

# Command Line Arguments

The simulator supports several optional arguments:

| Argument                  | Description                             | Default         |
| ------------------------- | --------------------------------------- | --------------- |
| `-n` or `--num-sequences` | Number of sequences to generate         | 10              |
| `-o` or `--output`        | Output FASTA file name                  | sequences.fasta |
| `--min-length`            | Minimum sequence length                 | 150             |
| `--max-length`            | Maximum sequence length                 | 900             |
| `--flank-probability`     | Probability of adding flanking regions  | 0.5             |
| `--max-flank-length`      | Maximum flank length                    | 100             |
| `--complete-probability`  | Probability of generating complete ORFs | 0.7             |

---

# Example Command

```bash
python main.py -n 5 -o test.fasta --min-length 120 --max-length 300
```

This command will:

* generate **5 RNA sequences**
* lengths between **120 and 300**
* save results to **test.fasta**

---

# FASTA Output Format

Each generated sequence is written in FASTA format.

Example:

```
>seq_001 length=210 gc_content=52.38 ambiguity=0.00 type=complete flanked=yes
AUGGCUAUGCUAGCUAGCUAGCUAGCUAGCUAGCUAGCUAGCUAGCUAGCUAUGCUAUGCUAGCUAGCUUAA
```

### Metadata Explanation

| Field      | Meaning                             |
| ---------- | ----------------------------------- |
| length     | Total sequence length               |
| gc_content | Percentage of G and C nucleotides   |
| ambiguity  | Percentage of ambiguous nucleotides |
| type       | complete ORF or partial sequence    |
| flanked    | whether flanking regions were added |

---

# Program Workflow

The program performs the following steps:

1. Parse command-line arguments.
2. Validate user input.
3. Generate sequences one by one.
4. Decide whether each sequence is **complete ORF or partial**.
5. Optionally add **flanking regions**.
6. Calculate metadata (length, GC content, ambiguity).
7. Write sequences to a **FASTA file**.

---

# Requirements

* Python 3.11
* Conda

No additional Python packages are required since the project uses only built-in Python libraries.

---

# Author

Mehrnoush Fereydouni

---

# License

This project is released under the GNU GENERAL PUBLIC License.
