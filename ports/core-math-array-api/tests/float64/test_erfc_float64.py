# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy as pyo3
import numpy
import pytest
from timeoutcontext import timeout

from core_math_array_api.float64 import erfc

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
def test_erfc_sample(backend: Backend, seed: int):
    xp = get_xp(backend)

    for xs in permuted_samples_unary_float64(xp, "erfc", seed=seed):
        check_unary_float64(xp, xs, erfc, pyo3.float64.erfc, "erfc")


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_erfc_worst_cases(backend: Backend, seed: int):
    xp = get_xp(backend)

    for xs in permuted_inputs_unary_float64(
        xp,
        parse_worst_cases_unary_float64(
            xp,
            Path("core-math-src", "core-math", "src", "binary64", "erfc", "erfc.wc")
            .read_text()
            .splitlines(),
        ),
        "erfc",
        seed=seed,
    ):
        check_unary_float64(xp, xs, erfc, pyo3.float64.erfc, "erfc")


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_erfc_random(backend: Backend, seed: int):
    xp = get_xp(backend)

    try:
        with timeout(1 * 60 + 1):
            for xs in random_unary_float64(xp, "erfc", seed=seed):
                check_unary_float64(xp, xs, erfc, pyo3.float64.erfc, "erfc")
    except TimeoutError:
        pass
