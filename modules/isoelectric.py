from Bio.SeqUtils.IsoelectricPoint import IsoelectricPoint


def calculate_isoelectric_point(sequence):
    """
    Calculate the theoretical isoelectric point (pI) of a protein.

    Parameters:
        sequence (str)

    Returns:
        float: Isoelectric point (pI)
    """

    sequence = sequence.upper().strip()

    try:
        ip = IsoelectricPoint(sequence)
        return round(ip.pi(), 2)

    except Exception as e:
        raise ValueError(f"Error calculating isoelectric point: {e}")