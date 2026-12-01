"""Developer tool: download raw single-cell datasets into data/.

Usage: python scripts/01_download.py merfish_brain
"""

import sys
import urllib.request

from biobench.data import DATASETS, dataset_dir


def download(name: str) -> None:
    folder = dataset_dir(name)
    folder.mkdir(parents=True, exist_ok=True)
    for filename, url in DATASETS[name]["files"].items():
        urllib.request.urlretrieve(url, folder / filename)


if __name__ == "__main__":
    download(sys.argv[1])
