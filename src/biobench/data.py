"""Dataset list and loading."""

from pathlib import Path

DATA_DIR = Path("data")

ABC_ATLAS = "https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com"

DATASETS = {
    # Yao et al. 2023, Allen whole mouse brain MERFISH: one male brain (638850),
    # 59 sections, 500 genes. Used by Nicheformer for cell type prediction.
    "merfish_brain": {
        "files": {
            "cells.csv": f"{ABC_ATLAS}/metadata/MERFISH-C57BL6J-638850/20241115/views/cell_metadata_with_cluster_annotation.csv",
            "genes.csv": f"{ABC_ATLAS}/metadata/MERFISH-C57BL6J-638850/20241115/gene.csv",
            "counts.h5ad": f"{ABC_ATLAS}/expression_matrices/MERFISH-C57BL6J-638850/20230830/C57BL6J-638850-raw.h5ad",
        },
        "label_column": "class",
        "species": "mouse",
    },
}


def dataset_dir(name: str) -> Path:
    """Folder where a dataset's files are stored."""
    return DATA_DIR / name
