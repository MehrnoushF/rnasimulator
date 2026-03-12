# -*- coding: utf-8 -*-

"""
Helper functions for the RNA sequence simulator.
"""

from typing import List, Tuple
import random

VALID_RNA_BASES = {"A", "U", "G", "C"}
AMBIGUITY_BASES = {"N", "R", "Y", "W", "S", "K", "M", "B", "D", "H", "V"}
STOP_CODONS = {"UAA", "UAG", "UGA"}
START_CODON = "AUG"


def get_gc_content(sequence: str) -> float:
    """
    Calculate GC content percentage for an RNA sequence.

    Args:
        sequence: RNA sequence string.

    Returns:
        GC content as a percentage from 0 to 100.

    Raises:
        ValueError: If sequence is empty or contains invalid characters.

    Example:
        >>> get_gc_content("AUGC")
        50.0
    """
    if not sequence:
        raise ValueError("Sequence cannot be empty.")

    sequence = sequence.upper()
    valid_chars = VALID_RNA_BASES | AMBIGUITY_BASES
    if any(base not in valid_chars for base in sequence):
        raise ValueError("Sequence contains invalid RNA characters.")

    gc_count = sum(1 for base in sequence if base in {"G", "C"})
    return (gc_count / len(sequence)) * 100


def get_ambiguity_content(sequence: str) -> float:
    """
    Calculate ambiguity content percentage for an RNA sequence.

    Args:
        sequence: RNA sequence string.

    Returns:
        Ambiguity content as a percentage from 0 to 100.

    Raises:
        ValueError: If sequence is empty or contains invalid characters.

    Example:
        >>> get_ambiguity_content("AUGN")
        25.0
    """
    if not sequence:
        raise ValueError("Sequence cannot be empty.")

    sequence = sequence.upper()
    valid_chars = VALID_RNA_BASES | AMBIGUITY_BASES
    if any(base not in valid_chars for base in sequence):
        raise ValueError("Sequence contains invalid RNA characters.")

    ambiguity_count = sum(1 for base in sequence if base in AMBIGUITY_BASES)
    return (ambiguity_count / len(sequence)) * 100


def generate_random_codon() -> str:
    """
    Generate a random RNA codon.

    Args:
        None

    Returns:
        A random 3-nucleotide RNA codon.

    Raises:
        None

    Example:
        >>> len(generate_random_codon())
        3
    """
    return "".join(random.choices(tuple(VALID_RNA_BASES), k=3))


def is_start_codon(codon: str) -> bool:
    """
    Check whether a codon is the RNA start codon.

    Args:
        codon: Codon string to evaluate.

    Returns:
        True if codon is AUG, otherwise False.

    Raises:
        ValueError: If codon length is not 3.

    Example:
        >>> is_start_codon("AUG")
        True
    """
    codon = codon.upper()
    if len(codon) != 3:
        raise ValueError("Codon must be exactly 3 nucleotides long.")
    return codon == START_CODON


def is_stop_codon(codon: str) -> bool:
    """
    Check whether a codon is a valid RNA stop codon.

    Args:
        codon: Codon string to evaluate.

    Returns:
        True if codon is UAA, UAG, or UGA, otherwise False.

    Raises:
        ValueError: If codon length is not 3.

    Example:
        >>> is_stop_codon("UAA")
        True
    """
    codon = codon.upper()
    if len(codon) != 3:
        raise ValueError("Codon must be exactly 3 nucleotides long.")
    return codon in STOP_CODONS


def generate_random_sequence(length: int) -> str:
    """
    Generate a random RNA sequence of a given length.

    Args:
        length: Desired sequence length.

    Returns:
        Random RNA sequence string.

    Raises:
        ValueError: If length is less than 1.

    Example:
        >>> len(generate_random_sequence(10))
        10
    """
    if length < 1:
        raise ValueError("Length must be at least 1.")
    return "".join(random.choices(tuple(VALID_RNA_BASES), k=length))


def write_fasta(sequences: List[Tuple[str, str, str]], output_file: str) -> None:
    """
    Write RNA sequences to a FASTA file.

    Args:
        sequences: List of tuples as (sequence_id, description, sequence).
        output_file: Output FASTA file path.

    Returns:
        None

    Raises:
        ValueError: If output_file is empty or a sequence record is invalid.
        OSError: If the file cannot be written.

    Example:
        >>> records = [("seq_001", "length=4", "AUGC")]
        >>> write_fasta(records, "test.fasta")
    """
    if not output_file.strip():
        raise ValueError("Output file path cannot be empty.")

    with open(output_file, "w", encoding="utf-8") as fasta_file:
        for record in sequences:
            if len(record) != 3:
                raise ValueError("Each sequence record must have 3 values.")
            sequence_id, description, sequence = record
            fasta_file.write(f">{sequence_id} {description}\n")
            fasta_file.write(f"{sequence}\n")