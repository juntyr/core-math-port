# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy as pyo3
import numpy
import pytest

from core_math_array_api.float16 import exp10m1
from core_math_array_api.utils import _view_uint16_as_float16

from .utils import BACKENDS, Backend, check_unary_float16, get_xp


@pytest.mark.parametrize("backend", BACKENDS)
@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def test_exp10m1_exhaustive(backend: Backend):
    xp = get_xp(backend)
    xs = _view_uint16_as_float16(xp, xp.arange(2**16, dtype=xp.uint16))

    check_unary_float16(xp, xs, exp10m1, pyo3.float16.exp10m1, "exp10m1")
