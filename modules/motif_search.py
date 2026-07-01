import re


def find_nglycosylation_sites(sequence):
    """
    Find N-glycosylation motifs.

    Pattern:
    N{P}[ST]{P}

    Meaning:
    N - Asparagine
    Not Proline
    S or T
    Not Proline
    """

    sequence = sequence.upper()

    pattern = r"N[^P][ST][^P]"

    matches = []

    for match in re.finditer(pattern, sequence):

        matches.append({
            "Motif": match.group(),
            "Start": match.start() + 1,
            "End": match.end()
        })

    return matches


def search_custom_motif(sequence, motif):
    """
    Search for a custom amino acid motif.

    Example:
    motif = RGD
    """

    sequence = sequence.upper()
    motif = motif.upper()

    matches = []

    for match in re.finditer(motif, sequence):

        matches.append({
            "Motif": match.group(),
            "Start": match.start() + 1,
            "End": match.end()
        })

    return matches