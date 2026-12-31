# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy as pyo3
import numpy
import pytest
from timeoutcontext import timeout

from core_math_array_api.float64 import atanpi

from .utils import (
    BACKENDS,
    Backend,
    check_unary_float64,
    get_xp,
    parse_worst_cases_unary_float64,
    permuted_inputs_unary_float64,
    permuted_samples_unary_float64,
    random_seed,
    random_unary_float64,
)


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_atanpi_sample(backend: Backend, seed: int):
    xp = get_xp(backend)

    for xs in permuted_samples_unary_float64(xp, "atanpi", seed=seed):
        check_unary_float64(xp, xs, atanpi, pyo3.float64.atanpi, "atanpi")


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_atanpi_worst_cases(backend: Backend, seed: int):
    xp = get_xp(backend)

    for xs in permuted_inputs_unary_float64(
        xp,
        parse_worst_cases_unary_float64(
            xp,
            Path("core-math-src", "core-math", "src", "binary64", "atanpi", "atanpi.wc")
            .read_text()
            .splitlines(),
        ),
        "atanpi",
        seed=seed,
    ):
        check_unary_float64(xp, xs, atanpi, pyo3.float64.atanpi, "atanpi")


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_atanpi_random(backend: Backend, seed: int):
    xp = get_xp(backend)

    try:
        with timeout(1 * 60 + 1):
            for xs in random_unary_float64(xp, "atanpi", seed=seed):
                check_unary_float64(xp, xs, atanpi, pyo3.float64.atanpi, "atanpi")
    except TimeoutError:
        pass
