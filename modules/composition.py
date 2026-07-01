from collections import Counter
import pandas as pd


def amino_acid_composition(sequence):
    """
    Calculate amino acid composition.

    Parameters:
        sequence (str)

    Returns:
        DataFrame containing:
        - Amino Acid
        - Count
        - Percentage
    """

    sequence = sequence.upper()

    total = len(sequence)

    counts = Counter(sequence)

    amino_acids = sorted(counts.keys())

    data = []

    for aa in amino_acids:

        count = counts[aa]

        percentage = round((count / total) * 100, 2)

        data.append({
            "Amino Acid": aa,
            "Count": count,
            "Percentage": percentage
        })

    df = pd.DataFrame(data)

    return df


def most_abundant(sequence):

    counts = Counter(sequence)

    aa = counts.most_common(1)[0]

    return aa


def least_abundant(sequence):

    counts = Counter(sequence)

    aa = min(counts.items(), key=lambda x: x[1])

    return aa