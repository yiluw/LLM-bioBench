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
        path = folder / filename
        if path.exists():
            print(f"skip  {path} (already there)")
            continue
        print(f"get   {path}")
        tmp = path.with_suffix(path.suffix + ".part")
        urllib.request.urlretrieve(url, tmp)
        tmp.rename(path)


if __name__ == "__main__":
    download(sys.argv[1])
