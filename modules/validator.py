# Standard 20 amino acids
VALID_AMINO_ACIDS = set("ACDEFGHIKLMNPQRSTVWY")


def validate_protein(sequence):
    """
    Validates a protein sequence.

    Parameters:
        sequence (str): Protein sequence

    Returns:
        tuple:
            (True, []) if valid
            (False, invalid_characters) if invalid
    """

    sequence = sequence.upper().strip()

    invalid = sorted(set(sequence) - VALID_AMINO_ACIDS)

    if invalid:
        return False, invalid

    return True, []