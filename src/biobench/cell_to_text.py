import numpy as np


def gene_means(X):
    # Nicheformer: each cell scaled to 10,000 counts, then the mean of each gene over cells that express it
    X = X / X.sum(axis=1, keepdims=True) * 10_000
    return np.nanmean(np.where(X > 0, X, np.nan), axis=0)


def cell_to_text(counts, genes, means):
    # Nicheformer: rank detected genes by expression relative to the gene's mean; ties alphabetical
    expr = counts / counts.sum() * 10_000 / means
    return ", ".join(genes[i] for i in np.lexsort((genes, -expr)) if counts[i] > 0)
