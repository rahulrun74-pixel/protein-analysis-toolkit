# Kyte-Doolittle Hydrophobicity Scale

HYDROPHOBICITY = {
    "A": 1.8,
    "R": -4.5,
    "N": -3.5,
    "D": -3.5,
    "C": 2.5,
    "Q": -3.5,
    "E": -3.5,
    "G": -0.4,
    "H": -3.2,
    "I": 4.5,
    "L": 3.8,
    "K": -3.9,
    "M": 1.9,
    "F": 2.8,
    "P": -1.6,
    "S": -0.8,
    "T": -0.7,
    "W": -0.9,
    "Y": -1.3,
    "V": 4.2,
}


def calculate_hydrophobicity(sequence):
    """
    Calculate the average hydrophobicity (GRAVY score)
    using the Kyte-Doolittle scale.
    """

    sequence = sequence.upper().strip()

    values = []

    for aa in sequence:
        if aa in HYDROPHOBICITY:
            values.append(HYDROPHOBICITY[aa])

    if not values:
        return 0

    return round(sum(values) / len(values), 3)


def hydrophobicity_profile(sequence):
    """
    Return residue-wise hydrophobicity values
    for plotting.
    """

    sequence = sequence.upper().strip()

    profile = []

    for i, aa in enumerate(sequence, start=1):
        if aa in HYDROPHOBICITY:
            profile.append({
                "Position": i,
                "Residue": aa,
                "Hydrophobicity": HYDROPHOBICITY[aa]
            })

    return profile