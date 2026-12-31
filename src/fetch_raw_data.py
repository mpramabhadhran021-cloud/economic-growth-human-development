"""
Downloads raw data files from canonical, commit-pinned source URLs where the source repository is accessible.

Run this before src/data_processing.py to regenerate data/raw/ from scratch.
See data/raw/SOURCES.md for full provenance, pinned revisions, and why these particular URLs
(official-data mirrors) are used instead of the UNDP/UN/World Bank sites
directly.
"""

import urllib.request
from pathlib import Path

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
(RAW / "owid_dimensions").mkdir(parents=True, exist_ok=True)

FILES = {
    "HDR23-24_HDI_Trends.xlsx":
        "https://raw.githubusercontent.com/openwashdata/worldhdi/ae163de5fe4dcc61a956c89a8f6b416ae20316c7/data-raw/"
        "HDR23-24_Statistical_Annex_HDI_Trends_Table.xlsx",
    "gdp_worldbank.csv":
        "https://raw.githubusercontent.com/datasets/gdp/079bcf960f830accb133890ee90b33f6e9dba49f/data/gdp.csv",
    "gini_worldbank.csv":
        "https://raw.githubusercontent.com/datasets/gini-index/105b4960b3214dfe2b7d09419969564b9a50ac4c/data/gini-index.csv",
    "population_worldbank.csv":
        "https://raw.githubusercontent.com/datasets/population/13c7dcdece37ddbdbe4272c92a9b16d237ce1c34/data/population.csv",
    "country_codes.csv":
        "https://raw.githubusercontent.com/datasets/country-codes/bd4cd96cf4401ac5e3afe64f0b16d6b9e4c15b96/data/country-codes.csv",
    "poverty_worldbank_pip.csv":
        "https://raw.githubusercontent.com/owid/poverty-data/main/datasets/pip_dataset.csv",
    "owid_dimensions/life_expectancy.csv":
        "https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/"
        "Life%20Expectancy%20(at%20birth)%20-%20World%20Bank%20(2015)/"
        "Life%20Expectancy%20(at%20birth)%20-%20World%20Bank%20(2015).csv",
    "owid_dimensions/expected_years_schooling.csv":
        "https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/"
        "Expected%20Years%20of%20Schooling%20-%20UNDP%20(2018)/"
        "Expected%20Years%20of%20Schooling%20-%20UNDP%20(2018).csv",
    "owid_dimensions/mean_years_schooling.csv":
        "https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/"
        "Years%20of%20Schooling%20-%20based%20on%20Lee-Lee%20(2016)%2C%20Barro-Lee%20"
        "(2018)%20and%20UNDP%20(2018)/Years%20of%20Schooling%20-%20based%20on%20"
        "Lee-Lee%20(2016)%2C%20Barro-Lee%20(2018)%20and%20UNDP%20(2018).csv",
}


def main():
    for rel_path, url in FILES.items():
        dest = RAW / rel_path
        print(f"Fetching {rel_path} ...")
        urllib.request.urlretrieve(url, dest)
        print(f"  -> data/raw/{rel_path} ({dest.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
