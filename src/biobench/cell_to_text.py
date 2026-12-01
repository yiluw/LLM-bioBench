import numpy as np


def cell_to_text(counts, genes):
    # detected genes, highest count first; ties alphabetical
    return ", ".join(genes[i] for i in np.lexsort((genes, -counts)) if counts[i] > 0)
