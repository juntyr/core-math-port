# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy as pyo3
from tqdm import tqdm

from core_math_array_api.float32 import atan2pi

from .utils import (
    check_binary_float32,
    get_xp,
    parse_worst_cases_binary_float32,
    samples_float32,
)


def test_atan2pi_sample():
    xp = get_xp()
    xs = samples_float32(xp)
    for x in tqdm(xs, total=xs.size, desc="atan2pi"):
        xs1, xs2 = xs, xp.broadcast_to(x, xs.shape)
        check_binary_float32(xp, xs1, xs2, atan2pi, pyo3.float32.atan2pi, "atan2pi")


def test_atan2pi_worst_cases():
    xp = get_xp()
    xs1, xs2 = parse_worst_cases_binary_float32(
        xp,
        Path("core-math-src", "core-math", "src", "binary32", "atan2pi", "atan2pif.wc")
        .read_text()
        .splitlines(),
    )
    check_binary_float32(xp, xs1, xs2, atan2pi, pyo3.float32.atan2pi, "atan2pi")
