
import pandas as pd
import matplotlib.pyplot as plt


def check_data(df):
    """
    Checks dataset size, missing values and duplicates.
    Used in 01-explore and 02-clean.
    """
    print("Rows and columns:", df.shape)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nDuplicate rows:", df.duplicated().sum())


def yearly_counts(df, start_year, end_year):
    """
    Counts auto theft reports by year.
    Adapted from Assignment 2 yearly analysis.
    Used in 02-clean for each data release.
    """
    selected = df[df["occ_year"].between(start_year, end_year)]

    counts = selected.groupby("occ_year").size().reset_index(
        name="Thefts"
    )

    return counts.rename(columns={"occ_year": "Year"})


def percentage_change(old, new):
    """
    Calculates percentage change between two values.
    Used in the key numbers cell in 03-story.
    """
    return ((new - old) / old) * 100


def line_chart(df, column, title, ylabel):
    """
    Creates a yearly line chart.
    Adapted from Assignment 2 visualizations.
    Used in all three chapters of 03-story.
    """
    plt.figure(figsize=(9, 5))
    plt.plot(df["Year"], df[column], marker="o")
    plt.title(title)
    plt.xlabel("Year")
    plt.ylabel(ylabel)
    plt.xticks(df["Year"], rotation=45)
    plt.ylim(bottom=0)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()
