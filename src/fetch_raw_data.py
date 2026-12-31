"""Download version-pinned raw inputs and record SHA-256 checksums.

The PIP CSV is a frozen input already committed under data/raw. Its former
upstream mirror is no longer reliably addressable, so this script verifies
the committed snapshot instead of downloading a mutable replacement.
"""
import hashlib
import json
import urllib.request
from pathlib import Path

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
(RAW / "owid_dimensions").mkdir(parents=True, exist_ok=True)

# Immutable source commit identifiers; do not replace with main/master.
FILES = {
    "HDR23-24_HDI_Trends.xlsx": "https://raw.githubusercontent.com/openwashdata/worldhdi/ae163de5fe4dcc61a956c89a8f6b416ae20316c7/data-raw/HDR23-24_Statistical_Annex_HDI_Trends_Table.xlsx",
    "gdp_worldbank.csv": "https://raw.githubusercontent.com/datasets/gdp/079bcf960f830accb133890ee90b33f6e9dba49f/data/gdp.csv",
    "gini_worldbank.csv": "https://raw.githubusercontent.com/datasets/gini-index/105b4960b3214dfe2b7d09419969564b9a50ac4c/data/gini-index.csv",
    "population_worldbank.csv": "https://raw.githubusercontent.com/datasets/population/13c7dcdece37ddbdbe4272c92a9b16d237ce1c34/data/population.csv",
    "country_codes.csv": "https://raw.githubusercontent.com/datasets/country-codes/bd4cd96cf4401ac5e3afe64f0b16d6b9e4c15b96/data/country-codes.csv",
    "owid_dimensions/life_expectancy.csv": "https://raw.githubusercontent.com/owid/owid-datasets/6155d4ca1ea14ef30e753010a25521eeb416e8a2/datasets/Life%20Expectancy%20(at%20birth)%20-%20World%20Bank%20(2015)/Life%20Expectancy%20(at%20birth)%20-%20World%20Bank%20(2015).csv",
    "owid_dimensions/expected_years_schooling.csv": "https://raw.githubusercontent.com/owid/owid-datasets/6155d4ca1ea14ef30e753010a25521eeb416e8a2/datasets/Expected%20Years%20of%20Schooling%20-%20UNDP%20(2018)/Expected%20Years%20of%20Schooling%20-%20UNDP%20(2018).csv",
    "owid_dimensions/mean_years_schooling.csv": "https://raw.githubusercontent.com/owid/owid-datasets/6155d4ca1ea14ef30e753010a25521eeb416e8a2/datasets/Years%20of%20Schooling%20-%20based%20on%20Lee-Lee%20(2016)%2C%20Barro-Lee%20(2018)%20and%20UNDP%20(2018)/Years%20of%20Schooling%20-%20based%20on%20Lee-Lee%20(2016)%2C%20Barro-Lee%20(2018)%20and%20UNDP%20(2018).csv",
}
FROZEN_INPUTS = ["poverty_worldbank_pip.csv"]

def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def main():
    manifest = {}
    for rel_path, url in FILES.items():
        dest = RAW / rel_path
        dest.parent.mkdir(parents=True, exist_ok=True)
        print(f"Fetching pinned source {rel_path} ...")
        urllib.request.urlretrieve(url, dest)
        manifest[rel_path] = {"sha256": sha256(dest), "source_url": url}
    for rel_path in FROZEN_INPUTS:
        dest = RAW / rel_path
        if not dest.exists():
            raise FileNotFoundError(f"Required frozen input {dest} is missing; restore the committed PIP snapshot.")
        manifest[rel_path] = {"sha256": sha256(dest), "source_url": "Committed frozen snapshot; see SOURCES.md"}
    target = RAW / "SHA256SUMS.json"
    target.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Wrote input checksum manifest: {target}")

if __name__ == "__main__":
    main()
