from pathlib import Path

DATA_DIR = Path("data")

DATASETS = {
    # published in Yao et al. 2023, used in Nicheformer (Tejada-Lapuerta et al. 2025)
    "merfish_brain": {
        "files": {
            "cells.csv": f"https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/metadata/MERFISH-C57BL6J-638850/20241115/views/cell_metadata_with_cluster_annotation.csv",
            "genes.csv": f"https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/metadata/MERFISH-C57BL6J-638850/20241115/gene.csv",
            "counts.h5ad": f"https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/expression_matrices/MERFISH-C57BL6J-638850/20230830/C57BL6J-638850-raw.h5ad",
        },
        "label_column": "class",
        "species": "mouse",
    },
}


def dataset_dir(name: str) -> Path:
    return DATA_DIR / name
