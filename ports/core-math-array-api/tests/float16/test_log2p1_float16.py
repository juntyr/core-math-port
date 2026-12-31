# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy as pyo3
import numpy
import pytest

from core_math_array_api.float16 import log2p1

from .utils import (
    BACKENDS,
    Backend,
    check_unary_float16,
    get_xp,
    permuted_exhaustive_unary_float16,
    random_seed,
)


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_log2p1_exhaustive(backend: Backend, seed: int):
    xp = get_xp(backend)

    for xs in permuted_exhaustive_unary_float16(xp, "log2p1", seed=seed):
        check_unary_float16(xp, xs, log2p1, pyo3.float16.log2p1, "log2p1")
