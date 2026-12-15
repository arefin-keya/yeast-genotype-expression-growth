"""Rebuild the bundled GWAS extract from the 35 original phenotype scans."""

import argparse
from pathlib import Path

import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scan_folder", type=Path, help="Folder with <trait>_GWAS.csv files")
    options = parser.parse_args()
    gwas_dir = Path(__file__).resolve().parent / "data/gwas"
    permutations = pd.read_csv(gwas_dir / "perm_pvalues.csv", dtype=str).astype(float)
    cutoffs = permutations.apply(lambda values: values.nsmallest(5).iloc[-1])
    if permutations.shape != (100, 35) or cutoffs.max() >= 0.0001:
        raise ValueError("Check the permutation table and extract cutoff.")

    selected_rows = []
    for trait in permutations:
        # Preserve the original text of numeric fields for round-trip precision.
        scan = pd.read_csv(
            options.scan_folder / f"{trait}_GWAS.csv", dtype=str, keep_default_na=False
        )
        p_values = scan["PValue"].astype(float)
        keep = (p_values <= 0.0001) | (p_values == p_values.min())
        selected_rows.append(scan.loc[keep].assign(Trait=trait))
    extract = pd.concat(selected_rows, ignore_index=True)
    extract.to_csv(gwas_dir / "gwas_extract.csv", index=False)
    print(f"Saved {len(extract)} rows for {extract.Trait.nunique()} traits.")


if __name__ == "__main__":
    main()
