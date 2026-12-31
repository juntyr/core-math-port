# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy as pyo3
import numpy
import pytest
from timeoutcontext import timeout

from core_math_array_api.float64 import exp10m1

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
def test_exp10m1_sample(backend: Backend, seed: int):
    xp = get_xp(backend)

    for xs in permuted_samples_unary_float64(xp, "exp10m1", seed=seed):
        check_unary_float64(xp, xs, exp10m1, pyo3.float64.exp10m1, "exp10m1")


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_exp10m1_worst_cases(backend: Backend, seed: int):
    xp = get_xp(backend)

    for xs in permuted_inputs_unary_float64(
        xp,
        parse_worst_cases_unary_float64(
            xp,
            Path(
                "core-math-src", "core-math", "src", "binary64", "exp10m1", "exp10m1.wc"
            )
            .read_text()
            .splitlines(),
        ),
        "exp10m1",
        seed=seed,
    ):
        check_unary_float64(xp, xs, exp10m1, pyo3.float64.exp10m1, "exp10m1")


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_exp10m1_random(backend: Backend, seed: int):
    xp = get_xp(backend)

    try:
        with timeout(1 * 60 + 1):
            for xs in random_unary_float64(xp, "exp10m1", seed=seed):
                check_unary_float64(xp, xs, exp10m1, pyo3.float64.exp10m1, "exp10m1")
    except TimeoutError:
        pass
