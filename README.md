# Does Economic Growth Translate into Human Development?

## What is this project?

This project studies the relationship between income and human development across countries.

I focus on whether countries with higher income per person also tend to have higher Human Development Index (HDI), and whether inequality and poverty are related to HDI after accounting for income.

## Research Questions

1. Is income per person associated with HDI?
2. Is inequality associated with HDI after controlling for income?
3. Is poverty associated with HDI?
4. Do countries with similar income levels have different HDI values?

## Data

I use data from the UNDP, World Bank, World Bank Poverty and Inequality Platform, and UN Statistics Division.

The main period is 1990–2022, with the 2022 cross-section used for the main analysis.

## Method

I use descriptive statistics, scatter plots, OLS regression, robust standard errors, VIF, the Breusch-Pagan test, functional-form checks, Cook's distance, a panel fixed-effects check, and several robustness checks.

The analysis focuses on statistical associations. It does not claim that income causes human development.

## Main Findings

Income per person is strongly associated with HDI in the cross-country data.

The relationship is smaller when looking only at changes within countries over time.

Inequality has a negative association with HDI in some specifications, but the result is less stable after adding poverty.

There is also substantial variation in HDI among countries with similar income levels.

## Repository

notebooks/01_data_exploration.ipynb — data and exploration
notebooks/02_statistical_analysis.ipynb — statistical analysis
data/ — source and processed data
figures/ — plots
report/ — project report
src/ — data preparation code

## How to Run

pip install -r requirements.txt
python src/fetch_raw_data.py
python src/data_processing.py
jupyter notebook notebooks/01_data_exploration.ipynb

Run Notebook 1 before Notebook 2.

## Limitations

The analysis is mainly observational and cross-sectional. Missing data, measurement differences, and omitted variables can affect the results.