# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT


import core_math_pyo3_numpy as pyo3
import numpy
import pytest
from timeoutcontext import timeout

from core_math_array_api.float32 import exp10m1

from .utils import (
    BACKENDS,
    Backend,
    check_unary_float32,
    get_xp,
    permuted_exhaustive_unary_float32,
    random_seed,
)


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_exp10m1_exhaustive(backend: Backend, seed: int):
    xp = get_xp(backend)

    try:
        with timeout(5 * 60 + 1):
            for xs in permuted_exhaustive_unary_float32(xp, "exp10m1", seed=seed):
                check_unary_float32(xp, xs, exp10m1, pyo3.float32.exp10m1, "exp10m1")
    except TimeoutError:
        pytest.xfail("slow exhaustive test")
