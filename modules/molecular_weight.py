from Bio.SeqUtils import molecular_weight


def calculate_molecular_weight(sequence):
    """
    Calculate the molecular weight of a protein sequence.

    Parameters:
        sequence (str)

    Returns:
        float: Molecular weight in Daltons (Da)
    """

    sequence = sequence.upper().strip()

    try:
        mw = molecular_weight(sequence, seq_type="protein")
        return round(mw, 2)

    except Exception as e:
        raise ValueError(f"Error calculating molecular weight: {e}")