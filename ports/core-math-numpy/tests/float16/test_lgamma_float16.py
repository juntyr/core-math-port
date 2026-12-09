# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy as pyo3
import numpy

from core_math_numpy.float16 import lgamma

from .utils import check_unary_binary_float16_int32


def test_lgamma_exhaustive():
    xs = numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16)
    check_unary_binary_float16_int32(xs, lgamma, pyo3.float16.lgamma, "lgamma")
