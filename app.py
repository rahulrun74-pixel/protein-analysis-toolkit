import streamlit as st
import pandas as pd

from modules.fasta_reader import read_fasta
from modules.validator import validate_protein
from modules.composition import amino_acid_composition
from modules.molecular_weight import calculate_molecular_weight
from modules.isoelectric import calculate_isoelectric_point
from modules.hydrophobicity import (
    calculate_hydrophobicity,
    hydrophobicity_profile,
)
from modules.motif_search import (
    find_nglycosylation_sites,
)
from modules.statistics import protein_statistics
from modules.visualization import (
    composition_bar_chart,
    composition_pie_chart,
    hydrophobicity_chart,
)

# -------------------------------------------------------
# Page Configuration
# -------------------------------------------------------

st.set_page_config(
    page_title="Protein Analysis Toolkit",
    page_icon="🧬",
    layout="wide",
)

# -------------------------------------------------------
# Custom CSS
# -------------------------------------------------------

st.markdown(
    """
    <style>

    .main{
        padding-top:20px;
    }

    h1{
        text-align:center;
        color:#00B4D8;
    }

    .metric-card{
        background:#F5F5F5;
        padding:15px;
        border-radius:12px;
        text-align:center;
        box-shadow:0px 2px 8px rgba(0,0,0,0.1);
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------------------------------------------
# Header
# -------------------------------------------------------

st.title("🧬 Protein Analysis Toolkit")

st.write(
    """
Analyze protein FASTA sequences using BioPython.

Features:

- Protein Validation
- Amino Acid Composition
- Molecular Weight
- Isoelectric Point
- Hydrophobicity
- Motif Search
- Interactive Charts
"""
)

# -------------------------------------------------------
# Sidebar
# -------------------------------------------------------

st.sidebar.title("Protein Toolkit")

uploaded_file = st.sidebar.file_uploader(
    "Upload Protein FASTA",
    type=["fasta", "fa", "faa", "txt"],
)

# -------------------------------------------------------
# Main Logic
# -------------------------------------------------------

if uploaded_file is not None:

    try:

        sequence, seq_id, description = read_fasta(uploaded_file)

    except Exception as e:

        st.error(e)

        st.stop()

    valid, invalid = validate_protein(sequence)

    if not valid:

        st.error(
            f"Invalid amino acids found: {', '.join(invalid)}"
        )

        st.stop()

    st.success("Protein sequence loaded successfully.")

    st.subheader("Sequence Information")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Sequence ID**")
        st.write(seq_id)

    with col2:
        st.write("**Description**")
        st.write(description)

    with st.expander("View Protein Sequence"):

        st.code(sequence)

    # ----------------------------------------------------
    # Statistics
    # ----------------------------------------------------

    stats = protein_statistics(sequence)

    st.subheader("Protein Statistics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Length",
        stats["Protein Length"],
    )

    c2.metric(
        "Mol. Weight",
        f"{stats['Molecular Weight (Da)']} Da",
    )

    c3.metric(
        "pI",
        stats["Isoelectric Point (pI)"],
    )

    c4.metric(
        "Hydrophobicity",
        stats["Average Hydrophobicity"],
    )
    # ----------------------------------------------------
    # Amino Acid Composition
    # ----------------------------------------------------

    st.subheader("Amino Acid Composition")

    composition_df = amino_acid_composition(sequence)

    st.dataframe(
        composition_df,
        use_container_width=True,
        hide_index=True
    )

    # ----------------------------------------------------
    # Charts
    # ----------------------------------------------------

    st.subheader("Composition Charts")

    bar_chart = composition_bar_chart(composition_df)
    pie_chart = composition_pie_chart(composition_df)

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            bar_chart,
            use_container_width=True
        )

    with col2:
        st.plotly_chart(
            pie_chart,
            use_container_width=True
        )

    # ----------------------------------------------------
    # Hydrophobicity Profile
    # ----------------------------------------------------

    st.subheader("Hydrophobicity Profile")

    profile = hydrophobicity_profile(sequence)

    hydro_chart = hydrophobicity_chart(profile)

    st.plotly_chart(
        hydro_chart,
        use_container_width=True
    )

    # ----------------------------------------------------
    # Sequence Properties
    # ----------------------------------------------------

    st.subheader("Sequence Properties")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Unique Amino Acids",
            stats["Unique Amino Acids"]
        )

    with col2:
        st.metric(
            "Most Abundant",
            stats["Most Abundant"]
        )

    with col3:
        st.metric(
            "Least Abundant",
            stats["Least Abundant"]
        )
    # ----------------------------------------------------
    # Motif Search
    # ----------------------------------------------------

    st.subheader("Motif Search")

    motifs = find_nglycosylation_sites(sequence)

    if motifs:

        st.success(
            f"{len(motifs)} N-Glycosylation motif(s) found."
        )

        motif_df = pd.DataFrame(motifs)

        st.dataframe(
            motif_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No N-Glycosylation motifs were found."
        )

    # ----------------------------------------------------
    # Download Results
    # ----------------------------------------------------

    st.subheader("Download Results")

    csv = composition_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Amino Acid Composition (CSV)",
        data=csv,
        file_name="protein_composition.csv",
        mime="text/csv",
    )

    # ----------------------------------------------------
    # Statistics Summary
    # ----------------------------------------------------

    st.subheader("Summary")

    summary_df = pd.DataFrame(
        list(stats.items()),
        columns=["Property", "Value"]
    )

    st.table(summary_df)

    # ----------------------------------------------------
    # Footer
    # ----------------------------------------------------

    st.markdown("---")

    st.markdown(
        """
        ### Protein Analysis Toolkit

        Developed using:

        - Python
        - Streamlit
        - BioPython
        - Plotly
        - Pandas

        Ideal for learning bioinformatics and analyzing protein sequences.
        """
    )

# --------------------------------------------------------
# No File Uploaded
# --------------------------------------------------------

else:

    st.info(
        "👈 Upload a Protein FASTA file from the sidebar to begin analysis."
    )