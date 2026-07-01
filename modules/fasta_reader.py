from Bio import SeqIO
from io import StringIO

def read_fasta(uploaded_file):
    """
    Reads a FASTA file uploaded through Streamlit.
    Returns:
        sequence (str)
        record_id (str)
        description (str)
    """
    try:
        content = uploaded_file.read().decode("utf-8")
        handle = StringIO(content)

        record = next(SeqIO.parse(handle, "fasta"))

        return (
            str(record.seq),
            record.id,
            record.description
        )

    except Exception as e:
        raise ValueError(f"Error reading FASTA file: {e}")