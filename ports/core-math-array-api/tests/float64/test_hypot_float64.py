# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy as pyo3
import numpy
import pytest
from timeoutcontext import timeout

from core_math_array_api.float64 import hypot

from .utils import (
    BACKENDS,
    Backend,
    check_binary_float64,
    get_xp,
    parse_worst_cases_binary_float64,
    permuted_inputs_binary_float64,
    permuted_samples_binary_float64,
    random_binary_float64,
    random_seed,
)


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_hypot_sample(backend: Backend, seed: int):
    xp = get_xp(backend)

    for xs1, xs2 in permuted_samples_binary_float64(xp, "hypot", seed=seed):
        check_binary_float64(xp, xs1, xs2, hypot, pyo3.float64.hypot, "hypot")


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_hypot_worst_cases(backend: Backend, seed: int):
    xp = get_xp(backend)

    for xs1, xs2 in permuted_inputs_binary_float64(
        xp,
        *parse_worst_cases_binary_float64(
            xp,
            Path("core-math-src", "core-math", "src", "binary64", "hypot", "hypot.wc")
            .read_text()
            .splitlines(),
        ),
        "hypot",
        seed=seed,
    ):
        check_binary_float64(xp, xs1, xs2, hypot, pyo3.float64.hypot, "hypot")


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_hypot_random(backend: Backend, seed: int):
    xp = get_xp(backend)

    try:
        with timeout(1 * 60 + 1):
            for xs1, xs2 in random_binary_float64(xp, "hypot", seed=seed):
                check_binary_float64(xp, xs1, xs2, hypot, pyo3.float64.hypot, "hypot")
    except TimeoutError:
        pass
