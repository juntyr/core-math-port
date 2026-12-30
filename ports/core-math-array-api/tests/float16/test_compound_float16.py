# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy as pyo3
import numpy
import pytest
from timeoutcontext import timeout

from core_math_array_api.float16 import compound

from .utils import (
    BACKENDS,
    Backend,
    check_binary_float16,
    get_xp,
    permuted_exhaustive_binary_float16,
    random_seed,
)


@pytest.mark.parametrize("backend,seed", [(b, random_seed()) for b in BACKENDS])
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_compound_exhaustive(backend: Backend, seed: int):
    xp = get_xp(backend)

    try:
        with timeout(5 * 60 + 1):
            for xs1, xs2 in permuted_exhaustive_binary_float16(
                xp, "compound", seed=seed
            ):
                check_binary_float16(
                    xp, xs1, xs2, compound, pyo3.float16.compound, "compound"
                )
    except TimeoutError:
        pytest.xfail("slow exhaustive test")
