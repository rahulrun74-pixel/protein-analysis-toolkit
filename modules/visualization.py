import pandas as pd
import plotly.express as px


def composition_bar_chart(df):
    """
    Create an interactive bar chart
    for amino acid composition.
    """

    fig = px.bar(
        df,
        x="Amino Acid",
        y="Count",
        text="Count",
        title="Amino Acid Composition"
    )

    fig.update_layout(
        xaxis_title="Amino Acid",
        yaxis_title="Count",
        template="plotly_white"
    )

    return fig


def composition_pie_chart(df):
    """
    Create an interactive pie chart
    for amino acid percentages.
    """

    fig = px.pie(
        df,
        names="Amino Acid",
        values="Count",
        title="Amino Acid Distribution"
    )

    return fig


def hydrophobicity_chart(profile):
    """
    Create a clean interactive Kyte-Doolittle
    hydrophobicity profile.

    For short sequences:
        Plot every residue.

    For very long sequences:
        Use averaged bins to avoid an overcrowded graph.
    """

    df = pd.DataFrame(profile)

    # Handle empty profile
    if df.empty:
        fig = px.line(
            title="Hydrophobicity Profile"
        )

        fig.update_layout(
            xaxis_title="Residue Position",
            yaxis_title="Kyte-Doolittle Hydrophobicity",
            template="plotly_white"
        )

        return fig

    # Maximum number of points displayed on the graph
    max_points = 2000

    if len(df) > max_points:

        # Calculate bin size
        bin_size = max(1, len(df) // max_points)

        # Create bins
        df["Bin"] = (df["Position"] - 1) // bin_size

        # Average hydrophobicity within each bin
        plot_df = (
            df.groupby("Bin", as_index=False)
            .agg(
                Position=("Position", "mean"),
                Hydrophobicity=("Hydrophobicity", "mean")
            )
        )

        fig = px.line(
            plot_df,
            x="Position",
            y="Hydrophobicity",
            title="Hydrophobicity Profile"
        )

    else:

        # For normal-sized proteins,
        # display every residue
        fig = px.line(
            df,
            x="Position",
            y="Hydrophobicity",
            hover_data=["Residue"],
            title="Hydrophobicity Profile"
        )

    # Add horizontal zero reference line
    fig.add_hline(
        y=0,
        line_dash="dash",
        annotation_text="Hydrophobicity = 0"
    )

    # Update graph layout
    fig.update_layout(
        xaxis_title="Residue Position",
        yaxis_title="Kyte-Doolittle Hydrophobicity",
        template="plotly_white",
        hovermode="x unified"
    )

    return fig