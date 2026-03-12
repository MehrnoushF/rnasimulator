# -*- coding: utf-8 -*-

"""
Simulator class for generating synthetic RNA sequences.
"""

import random
from typing import List, Tuple

from sequence_lib import (
    STOP_CODONS,
    START_CODON,
    generate_random_codon,
    generate_random_sequence,
    get_ambiguity_content,
    get_gc_content,
    is_stop_codon,
    write_fasta,
)


class Simulator:
    """
    Generate synthetic RNA sequences and save them in FASTA format.
    """

    def __init__(
        self,
        number_of_sequences: int,
        minimum_length: int,
        maximum_length: int,
        flanking_probability: float,
        maximum_flank_length: int,
        complete_orf_probability: float,
        output_file: str,
    ) -> None:
        """
        Initialize the simulator with user-defined parameters.

        Args:
            number_of_sequences: Number of RNA sequences to generate.
            minimum_length: Minimum ORF/core length.
            maximum_length: Maximum ORF/core length.
            flanking_probability: Probability of adding flanks.
            maximum_flank_length: Maximum length of each flank.
            complete_orf_probability: Probability of generating a complete ORF.
            output_file: Path to output FASTA file.

        Returns:
            None

        Raises:
            ValueError: If any input parameter is invalid.

        Example:
            >>> sim = Simulator(5, 150, 300, 0.5, 50, 0.7, "out.fasta")
        """
        if number_of_sequences < 1:
            raise ValueError("number_of_sequences must be at least 1.")
        if minimum_length < 1:
            raise ValueError("minimum_length must be at least 1.")
        if maximum_length < minimum_length:
            raise ValueError("maximum_length must be >= minimum_length.")
        if not 0 <= flanking_probability <= 1:
            raise ValueError("flanking_probability must be between 0 and 1.")
        if maximum_flank_length < 0:
            raise ValueError("maximum_flank_length cannot be negative.")
        if not 0 <= complete_orf_probability <= 1:
            raise ValueError("complete_orf_probability must be between 0 and 1.")
        if not output_file.strip():
            raise ValueError("output_file cannot be empty.")

        self.number_of_sequences = number_of_sequences
        self.minimum_length = minimum_length
        self.maximum_length = maximum_length
        self.flanking_probability = flanking_probability
        self.maximum_flank_length = maximum_flank_length
        self.complete_orf_probability = complete_orf_probability
        self.output_file = output_file

    def generate_complete_orf(self, target_length: int) -> str:
        """
        Generate a complete RNA ORF with start and stop codons.

        Args:
            target_length: Desired ORF length.

        Returns:
            A complete ORF sequence.

        Raises:
            ValueError: If target_length is invalid.

        Example:
            >>> sim.generate_complete_orf(150)
        """
        if target_length < 6:
            raise ValueError("Complete ORF target_length must be at least 6.")

        target_length -= target_length % 3
        if target_length < 6:
            target_length = 6

        middle_codon_count = (target_length // 3) - 2
        sequence = START_CODON

        for _ in range(middle_codon_count):
            codon = generate_random_codon()
            while is_stop_codon(codon):
                codon = generate_random_codon()
            sequence += codon

        sequence += random.choice(tuple(STOP_CODONS))
        return sequence

    def generate_partial_orf(self, target_length: int) -> str:
        """
        Generate a partial RNA sequence.

        Args:
            target_length: Desired sequence length.

        Returns:
            A random RNA sequence.

        Raises:
            ValueError: If target_length is invalid.

        Example:
            >>> sim.generate_partial_orf(100)
        """
        if target_length < 1:
            raise ValueError("Partial ORF target_length must be at least 1.")
        return generate_random_sequence(target_length)

    def add_flanks(self, core_sequence: str) -> Tuple[str, str]:
        """
        Optionally add left and right flanking regions.

        Args:
            core_sequence: ORF or partial sequence.

        Returns:
            Tuple of (final_sequence, flanked_status).

        Raises:
            ValueError: If core_sequence is empty.

        Example:
            >>> sim.add_flanks("AUGGCUUAA")
        """
        if not core_sequence:
            raise ValueError("core_sequence cannot be empty.")

        if random.random() < self.flanking_probability:
            left_len = random.randint(0, self.maximum_flank_length)
            right_len = random.randint(0, self.maximum_flank_length)
            left_flank = generate_random_sequence(left_len) if left_len > 0 else ""
            right_flank = generate_random_sequence(right_len) if right_len > 0 else ""
            return left_flank + core_sequence + right_flank, "yes"

        return core_sequence, "no"

    def build_description(
        self,
        final_sequence: str,
        sequence_type: str,
        flanked_status: str,
    ) -> str:
        """
        Build FASTA description metadata for a sequence.

        Args:
            final_sequence: Final RNA sequence.
            sequence_type: 'complete' or 'partial'.
            flanked_status: 'yes' or 'no'.

        Returns:
            Description string for FASTA header.

        Raises:
            ValueError: If inputs are invalid.

        Example:
            >>> sim.build_description("AUGC", "partial", "no")
        """
        if not final_sequence:
            raise ValueError("final_sequence cannot be empty.")
        if sequence_type not in {"complete", "partial"}:
            raise ValueError("sequence_type must be 'complete' or 'partial'.")
        if flanked_status not in {"yes", "no"}:
            raise ValueError("flanked_status must be 'yes' or 'no'.")

        length = len(final_sequence)
        gc_content = get_gc_content(final_sequence)
        ambiguity_content = get_ambiguity_content(final_sequence)

        return (
            f"length={length} "
            f"gc_content={gc_content:.2f} "
            f"ambiguity={ambiguity_content:.2f} "
            f"type={sequence_type} "
            f"flanked={flanked_status}"
        )

    def generate_one_sequence(self, index: int) -> Tuple[str, str, str]:
        """
        Generate one RNA sequence record.

        Args:
            index: Sequence index.

        Returns:
            Tuple of (sequence_id, description, final_sequence).

        Raises:
            ValueError: If index is invalid.

        Example:
            >>> sim.generate_one_sequence(1)
        """
        if index < 1:
            raise ValueError("index must be at least 1.")

        sequence_id = f"seq_{index:03d}"
        target_length = random.randint(self.minimum_length, self.maximum_length)

        if random.random() < self.complete_orf_probability:
            sequence_type = "complete"
            core_sequence = self.generate_complete_orf(target_length)
        else:
            sequence_type = "partial"
            core_sequence = self.generate_partial_orf(target_length)

        final_sequence, flanked_status = self.add_flanks(core_sequence)
        description = self.build_description(
            final_sequence,
            sequence_type,
            flanked_status,
        )
        return sequence_id, description, final_sequence

    def generate_all_sequences(self) -> List[Tuple[str, str, str]]:
        """
        Generate all requested RNA sequence records.

        Args:
            None

        Returns:
            List of FASTA-ready sequence records.

        Raises:
            None

        Example:
            >>> sim.generate_all_sequences()
        """
        records = []
        for index in range(1, self.number_of_sequences + 1):
            records.append(self.generate_one_sequence(index))
        return records

    def save_sequences(self) -> None:
        """
        Generate all sequences and write them to a FASTA file.

        Args:
            None

        Returns:
            None

        Raises:
            OSError: If output file cannot be written.

        Example:
            >>> sim.save_sequences()
        """
        records = self.generate_all_sequences()
        write_fasta(records, self.output_file)