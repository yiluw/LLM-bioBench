"""python scripts/02_build.py <dataset>"""

import sys

from biobench.tasks.celltype import build

build(sys.argv[1])
