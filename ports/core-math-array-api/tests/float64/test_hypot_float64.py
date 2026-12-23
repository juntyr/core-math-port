# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy as pyo3
from tqdm import tqdm

from core_math_array_api.float64 import hypot

from .utils import (
    check_binary_float64,
    get_xp,
    parse_worst_cases_binary_float64,
    samples_float64,
)


def test_hypot_sample():
    xp = get_xp()
    xs = samples_float64(xp)
    for x in tqdm(xs, total=xs.size, desc="hypot"):
        xs1, xs2 = xs, xp.broadcast_to(x, xs.shape)
        check_binary_float64(xp, xs1, xs2, hypot, pyo3.float64.hypot, "hypot")


def test_hypot_worst_cases():
    xp = get_xp()
    xs1, xs2 = parse_worst_cases_binary_float64(
        xp,
        Path("core-math-src", "core-math", "src", "binary64", "hypot", "hypot.wc")
        .read_text()
        .splitlines(),
    )
    check_binary_float64(xp, xs1, xs2, hypot, pyo3.float64.hypot, "hypot")
