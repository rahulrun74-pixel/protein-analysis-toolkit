from modules.molecular_weight import calculate_molecular_weight
from modules.isoelectric import calculate_isoelectric_point
from modules.hydrophobicity import calculate_hydrophobicity
from modules.composition import (
    most_abundant,
    least_abundant
)


def protein_statistics(sequence):
    """
    Generate a complete statistics summary for a protein.
    """

    sequence = sequence.upper().strip()

    stats = {
        "Protein Length": len(sequence),
        "Unique Amino Acids": len(set(sequence)),
        "Molecular Weight (Da)": calculate_molecular_weight(sequence),
        "Isoelectric Point (pI)": calculate_isoelectric_point(sequence),
        "Average Hydrophobicity": calculate_hydrophobicity(sequence),
    }

    most = most_abundant(sequence)
    least = least_abundant(sequence)

    stats["Most Abundant"] = f"{most[0]} ({most[1]})"
    stats["Least Abundant"] = f"{least[0]} ({least[1]})"

    return stats