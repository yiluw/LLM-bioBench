import json

import anndata as ad
import pandas as pd
from inspect_ai import Task, task
from inspect_ai.dataset import MemoryDataset, Sample
from inspect_ai.scorer import CORRECT, INCORRECT, SampleScore, Score, metric, scorer
from inspect_ai.solver import generate
from sklearn.metrics import f1_score

from biobench.cell_to_text import cell_to_text
from biobench.data import DATA_DIR, DATASETS, dataset_dir

PROMPT = """Below are the genes detected in one cell from a {species} brain, measured by MERFISH, ordered from highest to lowest count.

{genes}

Which of these cell types is it?
{classes}

Answer with the cell type name only."""


def samples_path(name):
    return DATA_DIR / "built" / f"{name}_celltype.jsonl"


def build(name, n=5000, min_per_class=20, seed=0):
    folder = dataset_dir(name)
    column = DATASETS[name]["label_column"]
    labels = pd.read_csv(folder / "cells.csv", usecols=["cell_label", column], index_col="cell_label")[column]

    # random cells, then topped up so every class has at least min_per_class
    picked = labels.sample(n, random_state=seed)
    for cls, count in labels.value_counts().items():
        missing = min(min_per_class, count) - (picked == cls).sum()
        if missing > 0:
            rest = labels[labels == cls].drop(picked.index, errors="ignore")
            picked = pd.concat([picked, rest.sample(missing, random_state=seed)])
    picked = picked.sample(frac=1, random_state=seed)

    adata = ad.read_h5ad(folder / "counts.h5ad", backed="r")
    rows = adata.obs_names.get_indexer(picked.index)
    order = rows.argsort()
    cells = adata[rows[order]].to_memory()[picked.index]
    keep = ~cells.var.gene_symbol.str.startswith("Blank").to_numpy()
    genes = cells.var.gene_symbol.to_numpy()[keep]
    X = cells.X[:, keep].toarray()

    path = samples_path(name)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for cell_id, label, counts in zip(picked.index, picked, X):
            # "30 Astro-Epen" -> "Astro-Epen"
            target = label.split(" ", 1)[1]
            f.write(json.dumps({"id": cell_id, "genes": cell_to_text(counts, genes), "target": target}) + "\n")


@metric
def macro_f1():
    def compute(scores: list[SampleScore]):
        return f1_score(
            [s.score.metadata["target"] for s in scores], [s.score.answer for s in scores], average="macro"
        )

    return compute


@metric
def weighted_f1():
    def compute(scores: list[SampleScore]):
        return f1_score(
            [s.score.metadata["target"] for s in scores], [s.score.answer for s in scores], average="weighted"
        )

    return compute


@scorer(metrics=[macro_f1(), weighted_f1()])
def exact_class():
    async def score(state, target):
        # the last line counts: some models reason before the label
        answer = (state.output.completion.strip().splitlines() or [""])[-1].strip().strip("*.").strip()
        return Score(
            value=CORRECT if answer == target.text else INCORRECT,
            answer=answer,
            metadata={"target": target.text},
        )

    return score


@task
def celltype(dataset="merfish_brain"):
    records = [json.loads(line) for line in open(samples_path(dataset))]
    classes = "\n".join(sorted({r["target"] for r in records}))
    species = DATASETS[dataset]["species"]
    samples = [
        Sample(
            id=r["id"],
            input=PROMPT.format(species=species, genes=r["genes"], classes=classes),
            target=r["target"],
        )
        for r in records
    ]
    return Task(dataset=MemoryDataset(samples), solver=generate(), scorer=exact_class())
