# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy as pyo3
import numpy
import pytest
from tqdm import tqdm

from core_math_array_api.float32 import pow

from .utils import (
    BACKENDS,
    Backend,
    check_binary_float32,
    get_xp,
    parse_worst_cases_binary_float32,
    samples_float32,
)


@pytest.mark.parametrize("backend", BACKENDS)
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_pow_sample(backend: Backend):
    xp = get_xp(backend)
    xs = samples_float32(xp)

    for x in tqdm(xs, total=xs.size, desc="pow"):
        xs1, xs2 = xs, xp.broadcast_to(x, xs.shape)
        check_binary_float32(xp, xs1, xs2, pow, pyo3.float32.pow, "pow")


@pytest.mark.parametrize("backend", BACKENDS)
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_pow_worst_cases(backend: Backend):
    xp = get_xp(backend)
    xs1, xs2 = parse_worst_cases_binary_float32(
        xp,
        Path("core-math-src", "core-math", "src", "binary32", "pow", "powf.wc")
        .read_text()
        .splitlines(),
    )

    check_binary_float32(xp, xs1, xs2, pow, pyo3.float32.pow, "pow")
