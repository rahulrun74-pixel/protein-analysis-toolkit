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
    Create a line chart of
    residue-wise hydrophobicity.
    """

    df = pd.DataFrame(profile)

    fig = px.line(
        df,
        x="Position",
        y="Hydrophobicity",
        hover_data=["Residue"],
        title="Hydrophobicity Profile"
    )

    fig.update_layout(
        xaxis_title="Residue Position",
        yaxis_title="Hydrophobicity",
        template="plotly_white"
    )

    return fig