# bintel-03-cleaning

[![EPIC Workflows](https://img.shields.io/badge/EPIC--Workflows-epic-green)](https://professional-analytics.github.io/epic/)
[![Python 3.14](https://img.shields.io/badge/python-3.14%2B-blue?logo=python)](./pyproject.toml)
[![MIT](https://img.shields.io/badge/license-see%20LICENSE-yellow.svg)](./LICENSE)

> Professional Python project: cleaning and preparing smart sales data for ETVL.

## Project Description

This project focuses on cleaning raw business data and preparing it
for the Extract, Transform, Verify, Load (ETVL) process.

We work with a realistic smart sales dataset containing
customers, products, and sales records with intentional data quality issues.

We learn to:

- remove duplicate rows and fix invalid values
- standardize inconsistent text fields (region casing)
- handle invalid dates and non-numeric sale amounts
- enforce foreign key integrity across tables
- verify data quality before and after cleaning
- save clean prepared data ready for loading to the warehouse

## Get Started

1. Complete [Setup](https://professional-analytics.github.io/setup/).
2. Follow the [EPIC Workflows](https://professional-analytics.github.io/epic/).
3. See the [Project Instructions](./docs/project-instructions.md) for this project.

For a short list of commands, see [CONTRIBUTING.md](./CONTRIBUTING.md).

## Run the Project

```shell
uv run python -m bizintel.app_case
uv run python -m bizintel.data_prep_case
```

Close any chart windows to continue.
Each command finishes with:

```text
========================
Executed successfully!
========================
```

The cleaned files appear in `data/prepared/`.

## Working Files

You'll work with these areas:

- **data/raw/** - raw smart sales CSV files (customers, products, sales)
- **docs/** - project narrative and documentation
- **src/bizintel/** - example code to run and copy
- **pyproject.toml** - update authorship & links
- **zensical.toml** - update authorship & links

You do not need to add to or modify `tests/`.

## Findings and Visuals

Replace this section with your own results, charts, and discussion.

![Total Sales by Region](./docs/images/Figure_1.png)

![Total Sales by Product Category](./docs/images/Figure_2.png)

## Project Documentation

[docs/index.md](docs/index.md)

## Citation

[CITATION.cff](./CITATION.cff)

## License

[MIT](./LICENSE)
