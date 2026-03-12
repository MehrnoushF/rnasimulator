# -*- coding: utf-8 -*-

"""
Command-line interface for the RNA sequence simulator.
"""

import argparse
import sys

from simulator import Simulator


def parse_arguments() -> argparse.Namespace:
    """
    Parse command-line arguments for the RNA simulator.

    Args:
        None

    Returns:
        Parsed command-line arguments as an argparse.Namespace object.

    Raises:
        None

    Example:
        >>> args = parse_arguments()
    """
    parser = argparse.ArgumentParser(
        description="Generate synthetic RNA sequences in FASTA format."
    )

    parser.add_argument(
        "-n",
        "--num-sequences",
        type=int,
        default=10,
        help="Number of sequences to generate (default: 10).",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=str,
        default="sequences.fasta",
        help="Output FASTA file name (default: sequences.fasta).",
    )
    parser.add_argument(
        "--min-length",
        type=int,
        default=150,
        help="Minimum core sequence length (default: 150).",
    )
    parser.add_argument(
        "--max-length",
        type=int,
        default=900,
        help="Maximum core sequence length (default: 900).",
    )
    parser.add_argument(
        "--flank-probability",
        type=float,
        default=0.5,
        help="Probability of adding flanks, between 0 and 1 (default: 0.5).",
    )
    parser.add_argument(
        "--max-flank-length",
        type=int,
        default=100,
        help="Maximum length of each flank (default: 100).",
    )
    parser.add_argument(
        "--complete-probability",
        type=float,
        default=0.7,
        help="Probability of generating a complete ORF, between 0 and 1 (default: 0.7).",
    )

    return parser.parse_args()


def validate_arguments(args: argparse.Namespace) -> None:
    """
    Validate command-line arguments.

    Args:
        args: Parsed command-line arguments.

    Returns:
        None

    Raises:
        ValueError: If one or more argument values are invalid.

    Example:
        >>> validate_arguments(args)
    """
    if args.num_sequences < 1:
        raise ValueError("num-sequences must be at least 1.")

    if args.min_length < 1:
        raise ValueError("min-length must be at least 1.")

    if args.max_length < args.min_length:
        raise ValueError("max-length must be greater than or equal to min-length.")

    if not 0 <= args.flank_probability <= 1:
        raise ValueError("flank-probability must be between 0 and 1.")

    if args.max_flank_length < 0:
        raise ValueError("max-flank-length cannot be negative.")

    if not 0 <= args.complete_probability <= 1:
        raise ValueError("complete-probability must be between 0 and 1.")

    if not args.output.strip():
        raise ValueError("output file name cannot be empty.")


def main() -> None:
    """
    Run the RNA sequence simulator from the command line.

    Args:
        None

    Returns:
        None

    Raises:
        SystemExit: Exits with code 0 on success or 1 on failure.

    Example:
        >>> main()
    """
    try:
        args = parse_arguments()
        validate_arguments(args)

        simulator = Simulator(
            number_of_sequences=args.num_sequences,
            minimum_length=args.min_length,
            maximum_length=args.max_length,
            flanking_probability=args.flank_probability,
            maximum_flank_length=args.max_flank_length,
            complete_orf_probability=args.complete_probability,
            output_file=args.output,
        )

        simulator.save_sequences()
        print(f"Successfully generated {args.num_sequences} RNA sequences.")
        print(f"Output written to: {args.output}")
        sys.exit(0)

    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()