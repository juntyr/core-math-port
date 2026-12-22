# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy as pyo3
from tqdm import tqdm

from core_math_array_api.float32 import compound

from .utils import (
    check_binary_float32,
    get_xp,
    parse_worst_cases_binary_float32,
    samples_float32,
)


def test_compound_sample():
    xp = get_xp()
    xs = samples_float32(xp)
    for x in tqdm(xs, total=xs.size, desc="compound"):
        xs1, xs2 = xs, xp.broadcast_to(x, xs.shape)
        check_binary_float32(xp, xs1, xs2, compound, pyo3.float32.compound, "compound")


def test_compound_worst_cases():
    xp = get_xp()
    xs1, xs2 = parse_worst_cases_binary_float32(
        xp,
        Path(
            "core-math-src", "core-math", "src", "binary32", "compound", "compoundf.wc"
        )
        .read_text()
        .splitlines(),
    )
    check_binary_float32(xp, xs1, xs2, compound, pyo3.float32.compound, "compound")
