# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT


import core_math_pyo3_numpy as pyo3
import numpy
import pytest
from timeoutcontext import timeout
from tqdm import tqdm

from core_math_array_api.float32 import acospi
from core_math_array_api.utils import _view_uint32_as_float32

from .utils import BACKENDS, Backend, check_unary_float32, get_xp


@pytest.mark.parametrize("backend", BACKENDS)
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_acospi_exhaustive(backend: Backend):
    xp = get_xp(backend)

    try:
        with timeout(5 * 60 + 1):
            for i in tqdm(range(2**16), desc="acospi"):
                xs = _view_uint32_as_float32(
                    xp, xp.arange((i) * (2**16), (i + 1) * (2**16), dtype=xp.uint32)
                )
                check_unary_float32(xp, xs, acospi, pyo3.float32.acospi, "acospi")
    except TimeoutError:
        pytest.xfail("slow exhaustive test")
