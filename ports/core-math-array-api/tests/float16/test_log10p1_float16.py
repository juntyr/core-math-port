# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy as pyo3

from core_math_array_api.float16 import log10p1
from core_math_array_api.utils import _view_uint16_as_float16

from .utils import check_unary_float16, get_xp


def test_log10p1_exhaustive():
    xp = get_xp()
    xs = _view_uint16_as_float16(xp, xp.arange(2**16, dtype=xp.uint16))
    check_unary_float16(xp, xs, log10p1, pyo3.float16.log10p1, "log10p1")
