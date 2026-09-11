from collections import Counter
import pandas as pd


def amino_acid_composition(sequence):
    """
    Calculate amino acid composition.
    """

    sequence = sequence.upper()
    sequence = sequence.replace(" ", "").replace("\n", "")

    total = len(sequence)

    if total == 0:
        return pd.DataFrame(
            columns=["Amino Acid", "Count", "Percentage"]
        )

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

    return pd.DataFrame(data)


def most_abundant(sequence):
    """
    Find the most abundant amino acid(s).
    """

    sequence = sequence.upper()
    sequence = sequence.replace(" ", "").replace("\n", "")

    counts = Counter(sequence)

    if not counts:
        return [], 0

    max_count = max(counts.values())

    most = [
        aa for aa, count in counts.items()
        if count == max_count
    ]

    most.sort()

    return most, max_count


def least_abundant(sequence):
    """
    Find the least abundant amino acid(s).
    """

    sequence = sequence.upper()
    sequence = sequence.replace(" ", "").replace("\n", "")

    counts = Counter(sequence)

    if not counts:
        return [], 0

    min_count = min(counts.values())

    least = [
        aa for aa, count in counts.items()
        if count == min_count
    ]

    least.sort()

    return least, min_count