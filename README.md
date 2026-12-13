# Toronto Auto Theft: Trends and Population Growth

## Project Overview

This project extends my Assignment 2 analysis of reported auto thefts in Toronto by combining auto theft records with population estimates. The analysis shows that reported auto thefts peaked in 2023 and declined afterward, even when changes in population were considered.

## Story Question

How have reported auto thefts changed in Toronto, and does accounting for population growth change our understanding of these trends?

## Data Sources

### Auto Theft Dataset

- Publisher: Toronto Police Service.
- Source: COMP-2040 Assignment 2, Report C.
- Download date: November 22, 2026.
- Coverage: 2014–2026.
- One row represents one reported auto theft event.
- Source link: https://learn.rrc.ca/d2l/common/dialogs/quickLink/quickLink.d2l?ou=759216&type=content&rcode=rrc-5393141

### Population Dataset

- Publisher: Statistics Canada.
- Table: 17-10-0155-01.
- Download date: December 13, 2026.
- Coverage: 2021–2025.
- One row represents an annual population estimate for Toronto.
- Source link: https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1710015501

## Project Structure

- earlier-work/: Original Assignment 2 files.
- data/raw/: Original datasets.
- data/clean/: Cleaned and combined dataset.
- notebooks/: Jupyter notebooks and reusable Python functions.
- figures/: Optional saved visualizations.

## Requirements

The following software and Python libraries are required:

- Python 3
- JupyterLab
- Pandas
- NumPy
- Matplotlib
- Seaborn

Install the required libraries:

```bash
pip install jupyterlab pandas numpy matplotlib seaborn
```

## How to Run the Project

Clone the repository:

```bash
git clone https://github.com/Miracle-creator-ace/toronto-auto-theft-project.git
```

Enter the project folder:

```bash
cd toronto-auto-theft-project
```

Start JupyterLab:

```bash
jupyter lab
```

Open the notebooks folder and run the notebooks in the following order:

1. 01-explore.ipynb — Explores the datasets and checks data quality.
2. 02-clean.ipynb — Cleans and combines the datasets using the year.
3. 03-story.ipynb — Presents the analysis, charts, interpretations and conclusion.

Restart the kernel and run all cells in each notebook before moving to the next notebook.

The cleaning notebook automatically creates the combined dataset inside data/clean/.

## Reusable Functions

The project_functions.py module contains functions that reduce repeated code.

| Function | Purpose |
|---|---|
| check_data() | Checks dataset size, missing values and duplicate rows. |
| yearly_counts() | Groups auto theft records by year. |
| percentage_change() | Calculates percentage increases and decreases. |
| line_chart() | Creates consistent yearly line charts. |

## Adding Fresh Data

Following the instructor's guidance, the 2026
records were used as the fresh data.

The records were extracted from the original
dataset and saved as data/raw/auto_theft_2026.csv.

The original dataset was preserved.

The 2026 records were excluded from the baseline
before being added back to avoid double counting.

The project was rerun using the updated settings.

Two clean datasets are produced:

- combined_data.csv: Population-adjusted analysis
  for 2021 to 2025.
- annual_theft.csv: Reported theft counts for
  2021 to 2026.

The 2026 data represents an incomplete year
and does not have a matching population estimate.


## Main Findings

- Reported auto thefts peaked in 2023.
- Toronto's population increased overall between 2021 and 2025.
- Reported auto theft rates declined after 2023.
- Accounting for population size did not change the overall conclusion.

## Limitations

The dataset only includes reported auto theft events. Population estimates do not represent the number of vehicles in Toronto.

The analysis does not establish the causes of changes in reported auto thefts.

The incomplete 2026 year was excluded from the annual comparison.

## Future Research

Future research could use the number of registered vehicles instead of population to investigate whether it provides a more accurate comparison of reported auto thefts.

## Course Information

Course: COMP-2040

Assignment: Assignment 3 — Building a Data Project