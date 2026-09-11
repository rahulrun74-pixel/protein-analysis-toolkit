import re


def find_nglycosylation_sites(sequence):
    """
    Find N-glycosylation motifs.

    Standard pattern:
    N-X-S/T

    Conditions:
    N = Asparagine
    X = Any amino acid except Proline (P)
    S/T = Serine (S) or Threonine (T)

    Returns:
        List of dictionaries containing:
        - Motif
        - Start
        - End
    """

    sequence = sequence.upper()
    sequence = sequence.replace(" ", "").replace("\n", "")

    matches = []

    # Scan every position to detect overlapping motifs
    for i in range(len(sequence) - 2):

        motif = sequence[i:i + 3]

        if (
            motif[0] == "N"
            and motif[1] != "P"
            and motif[2] in ["S", "T"]
        ):
            matches.append({
                "Motif": motif,
                "Start": i + 1,
                "End": i + 3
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