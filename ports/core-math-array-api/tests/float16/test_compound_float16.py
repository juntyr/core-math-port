# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy as pyo3
import numpy
import pytest
from timeoutcontext import timeout
from tqdm import tqdm

from core_math_array_api.float16 import compound
from core_math_array_api.utils import _view_uint16_as_float16

from .utils import BACKENDS, Backend, check_binary_float16, get_xp


@pytest.mark.parametrize("backend", BACKENDS)
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_compound_exhaustive(backend: Backend):
    xp = get_xp(backend)
    xs = _view_uint16_as_float16(xp, xp.arange(2**16, dtype=xp.uint16))

    try:
        with timeout(5 * 60 + 1):
            for x in tqdm(xs, total=xs.size, desc="compound"):
                xs1, xs2 = xs, xp.broadcast_to(x, xs.shape)
                check_binary_float16(
                    xp, xs1, xs2, compound, pyo3.float16.compound, "compound"
                )
    except TimeoutError:
        pytest.xfail("slow exhaustive test")
