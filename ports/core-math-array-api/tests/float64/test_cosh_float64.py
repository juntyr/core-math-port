# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy as pyo3
import numpy
import pytest

from core_math_array_api.float64 import cosh

from .utils import (
    BACKENDS,
    Backend,
    check_unary_float64,
    get_xp,
    parse_worst_cases_unary_float64,
    samples_float64,
)


@pytest.mark.parametrize("backend", BACKENDS)
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_cosh_sample(backend: Backend):
    xp = get_xp(backend)
    xs = samples_float64(xp)

    check_unary_float64(xp, xs, cosh, pyo3.float64.cosh, "cosh")


@pytest.mark.parametrize("backend", BACKENDS)
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_cosh_worst_cases(backend: Backend):
    xp = get_xp(backend)
    xs = parse_worst_cases_unary_float64(
        xp,
        Path("core-math-src", "core-math", "src", "binary64", "cosh", "cosh.wc")
        .read_text()
        .splitlines(),
    )

    check_unary_float64(xp, xs, cosh, pyo3.float64.cosh, "cosh")
