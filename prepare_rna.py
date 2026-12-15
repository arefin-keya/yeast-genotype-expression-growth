"""Extract candidate RNA records from the original Caudal et al. table."""

import argparse
import gzip
from pathlib import Path

import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rna_file", type=Path, help="Unzipped Caudal RNA table")
    options = parser.parse_args()
    root = Path(__file__).resolve().parent
    terms = set((root / "data/rna/rna_search_terms.txt").read_text().splitlines())
    fields = ["systematic_name", "gene_name", "ORF"]
    columns = fields + ["Strain", "count", "tpm", "pan_absence"]
    # Keep the original count and TPM strings to avoid rounding during export.
    batches = pd.read_csv(
        options.rna_file,
        encoding="latin1",
        usecols=columns,
        dtype=str,
        keep_default_na=False,
        chunksize=200_000,
    )
    matches = [
        batch.loc[batch[fields].isin(terms).any(axis=1), columns].copy()
        for batch in batches
    ]
    selected = pd.concat(matches, ignore_index=True)
    if selected.Strain.nunique() != 969:
        raise ValueError("Check the RNA source file and search terms.")
    destination = root / "data/rna/caudal_candidate_rna.csv.gz"
    destination.parent.mkdir(exist_ok=True)
    with gzip.GzipFile(destination, "wb", mtime=0) as output:
        output.write(selected.to_csv(index=False).encode("latin1"))
    print(
        len(selected),
        "rows,",
        selected.Strain.nunique(),
        "isolates,",
        selected.ORF.nunique(),
        "ORFs",
    )


if __name__ == "__main__":
    main()
