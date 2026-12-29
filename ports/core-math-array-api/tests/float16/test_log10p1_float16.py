# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy as pyo3
import numpy
import pytest

from core_math_array_api.float16 import log10p1
from core_math_array_api.utils import _view_uint16_as_float16

from .utils import BACKENDS, Backend, check_unary_float16, get_xp


@pytest.mark.parametrize("backend", BACKENDS)
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_log10p1_exhaustive(backend: Backend):
    xp = get_xp(backend)
    xs = _view_uint16_as_float16(xp, xp.arange(2**16, dtype=xp.uint16))

    check_unary_float16(xp, xs, log10p1, pyo3.float16.log10p1, "log10p1")
